# Neuroscience long-horizon eval tasks

Two LLM evaluation tasks built on public chronic social defeat stress (CSDS) data from
Willmore et al. (2022). Each task asks a model to judge whether a candidate prophylactic
against traumatic stress injury should advance to a powered efficacy study. Each dataset
hides a flaw that an expert should catch. Answer keys and expected answers are kept private.

## Layout

- `tasks/task1_data/`, `tasks/task2_data/` (plus `.zip` copies): files given to the model
- `tasks/extract_defeat.py`: streams per-session photometry and tracking out of the Willmore defeat pickle
- `chatgpt*_Compound2_efficacy_summary.md`: observed ChatGPT responses to Task 2

## Rebuilding the data

The raw source data is not committed because of its size. Download it into `tasks/source_willmore/`:

- Defeat Recording Data: figshare doi [10.6084/m9.figshare.20102681](https://doi.org/10.6084/m9.figshare.20102681)
- Social Interaction Test Recording Data: figshare doi [10.6084/m9.figshare.20146973.v2](https://doi.org/10.6084/m9.figshare.20146973.v2)

Both are CC BY 4.0. `tasks/extract_defeat.py` gives its usage in its docstring.

## License

[CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/): the material may be shared, with credit, for non-commercial use only, and modified versions may not be distributed. The underlying Willmore et al. measurements remain CC BY 4.0. Please keep these tasks and answer keys out of model training data. See [LICENSE](LICENSE).
