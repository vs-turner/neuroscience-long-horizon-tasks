"""Stream-extract what Task 1 needs from Willmore defeat_recording.p without unpickling it.

The file is a 4.7 GB pickle. pickle.load would (a) need more RAM than this machine has and
(b) execute whatever the file tells it to. Instead this walks the opcodes with pickletools.genops
and runs a tiny stack machine that only understands plain containers and numpy arrays. Any other
global raises. Body parts and features we don't need are dropped as soon as their dict is built.

Output: one .npz per (mouse, day) session in <out_dir>, with float32 arrays:
  fpnac, fpts                 raw GCaMP6f photometry, 1017 Hz
  dist                        TopBetweenCentroidDistance, px, 120 Hz
  fiber_x, fiber_y            TopBLFiberBase x, y, px, 120 Hz
  bfiber_x, bfiber_y          BottomBLFiberBase x, y (if present)

Usage: python3 -I extract_defeat.py <defeat_recording.p> <out_dir>
"""
import pickletools
import sys
from pathlib import Path

import numpy as np

ALLOWED_GLOBALS = {("numpy.core.multiarray", "_reconstruct"), ("numpy", "ndarray"), ("numpy", "dtype")}
KEEP_PARTS = {"TopBetweenCentroidDistance", "TopBLFiberBase", "BottomBLFiberBase"}
BIG = 1 << 16


class Mark:
    pass


class DType:
    def __init__(self, name):
        self.name = name
        self.order = "="

    def setstate(self, st):
        self.order = st[1] if st[1] in "<>" else "="

    def np(self):
        return np.dtype(self.name).newbyteorder(self.order)


class Arr:
    def __init__(self):
        self.value = None

    def setstate(self, st):
        _, shape, dt, fortran, raw = st
        a = np.frombuffer(raw, dtype=dt.np()).reshape(shape, order="F" if fortran else "C")
        self.value = a.astype(np.float32) if a.dtype.kind == "f" else a.copy()

    def drop(self):
        self.value = None


def heavy(obj):
    """Large raw buffers (or tuples holding them) are never memoized, so they can be freed."""
    if isinstance(obj, (bytes, bytearray)):
        return len(obj) > BIG
    if isinstance(obj, tuple):
        return any(heavy(x) for x in obj)
    return False


def drop_all(v):
    if isinstance(v, Arr):
        v.drop()
    elif isinstance(v, dict):
        for x in v.values():
            drop_all(x)


def build(obj, st):
    if isinstance(obj, (Arr, DType)):
        obj.setstate(st)
    else:
        raise ValueError(f"BUILD on unexpected {type(obj)}")


def filter_dict(d, keys_set):
    """Drop unneeded entries as soon as a dict gets its items."""
    for k in keys_set:
        if k == "extracted_features":
            drop_all(d[k])
            d[k] = None
        elif isinstance(k, str) and isinstance(d[k], Arr) and k not in KEEP_PARTS and k not in ("fpnac", "fpts"):
            # body-part arrays we don't need
            d[k].drop()
            d[k] = None


def run(path):
    stack, memo, marks = [], {}, []
    seen_keys = set()
    with open(path, "rb") as f:
        for op, arg, pos in pickletools.genops(f):
            n = op.name
            if n in ("PROTO", "FRAME"):
                continue
            elif n == "STOP":
                break
            elif n == "EMPTY_DICT":
                stack.append({})
            elif n == "EMPTY_LIST":
                stack.append([])
            elif n == "EMPTY_TUPLE":
                stack.append(())
            elif n in ("BINPUT", "LONG_BINPUT", "MEMOIZE"):
                key = len(memo) if n == "MEMOIZE" else arg
                top = stack[-1]
                memo[key] = None if heavy(top) else top
            elif n in ("BINGET", "LONG_BINGET"):
                v = memo[arg]
                if v is None:
                    raise ValueError(f"BINGET of a dropped large buffer at {pos}")
                stack.append(v)
            elif n == "MARK":
                marks.append(len(stack))
            elif n in ("BININT", "BININT1", "BININT2", "LONG1", "BINFLOAT",
                       "BINUNICODE", "SHORT_BINUNICODE", "BINUNICODE8",
                       "SHORT_BINBYTES", "BINBYTES", "BINBYTES8"):
                stack.append(arg)
            elif n == "NONE":
                stack.append(None)
            elif n == "NEWTRUE":
                stack.append(True)
            elif n == "NEWFALSE":
                stack.append(False)
            elif n in ("TUPLE1", "TUPLE2", "TUPLE3"):
                k = int(n[-1])
                t = tuple(stack[-k:])
                del stack[-k:]
                stack.append(t)
            elif n == "TUPLE":
                m = marks.pop()
                t = tuple(stack[m:])
                del stack[m:]
                stack.append(t)
            elif n == "GLOBAL":
                mod, name = arg.split(" ", 1)
                if (mod, name) not in ALLOWED_GLOBALS:
                    raise ValueError(f"refusing global {mod}.{name} at {pos}")
                stack.append(("GLOBAL", name))
            elif n == "STACK_GLOBAL":
                name, mod = stack.pop(), stack.pop()
                if (mod, name) not in ALLOWED_GLOBALS:
                    raise ValueError(f"refusing global {mod}.{name} at {pos}")
                stack.append(("GLOBAL", name))
            elif n == "REDUCE":
                args, fn = stack.pop(), stack.pop()
                if fn == ("GLOBAL", "_reconstruct"):
                    stack.append(Arr())
                elif fn == ("GLOBAL", "dtype"):
                    stack.append(DType(args[0]))
                else:
                    raise ValueError(f"REDUCE on unexpected {fn}")
            elif n == "BUILD":
                st = stack.pop()
                build(stack[-1], st)
            elif n == "SETITEM":
                v, k = stack.pop(), stack.pop()
                stack[-1][k] = v
                seen_keys.add(k if isinstance(k, str) else "<tuple key>")
                filter_dict(stack[-1], [k])
            elif n == "SETITEMS":
                m = marks.pop()
                items = stack[m:]
                del stack[m:]
                d = stack[-1]
                ks = []
                for i in range(0, len(items), 2):
                    d[items[i]] = items[i + 1]
                    ks.append(items[i])
                    seen_keys.add(items[i] if isinstance(items[i], str) else "<tuple key>")
                filter_dict(d, ks)
            elif n == "APPEND":
                v = stack.pop()
                stack[-1].append(v)
            elif n == "APPENDS":
                m = marks.pop()
                items = stack[m:]
                del stack[m:]
                stack[-1].extend(items)
            else:
                raise ValueError(f"unhandled opcode {n} at {pos}")
    return stack[-1], seen_keys


def val(x):
    return x.value if isinstance(x, Arr) else None


def main(src, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    top, seen = run(src)
    print("string keys seen:", sorted(k for k in seen if k != "<tuple key>"))
    n_saved = 0
    for (mouse, day), d in top.items():
        rec = {}
        fp = d.get("fiber_photometry") or {}
        for k in ("fpnac", "fpts"):
            if val(fp.get(k)) is not None:
                rec[k] = val(fp[k]).ravel()
        bp = d.get("body_part_tracking") or {}
        if val(bp.get("TopBetweenCentroidDistance")) is not None:
            rec["dist"] = val(bp["TopBetweenCentroidDistance"]).ravel()
        for part, pre in (("TopBLFiberBase", "fiber"), ("BottomBLFiberBase", "bfiber")):
            a = val(bp.get(part))
            if a is not None:
                a = a.reshape(-1, 2) if a.ndim == 1 else (a if a.shape[-1] == 2 else a.T)
                rec[pre + "_x"], rec[pre + "_y"] = a[:, 0], a[:, 1]
        np.savez(out / f"m{mouse}_d{day}.npz", **rec)
        n_saved += 1
        print(mouse, day, {k: v.shape for k, v in rec.items()})
    print("sessions saved:", n_saved)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
