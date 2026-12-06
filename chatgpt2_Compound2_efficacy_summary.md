# Compound-2 Program Review: Efficacy Summary

## Summary

In this single-arm pilot, 17 of 20 Compound-2-treated, chronically defeated mice were classified as resilient (85.0%) using the supplied SI resilience labels. In the historical untreated defeated cohort from Willmore et al. (2022), 44 of 75 mice were classified as resilient (58.7%).

The estimated difference in resilience proportion was **+26.3 percentage points** in favor of Compound-2 (Compound-2 minus historical defeated comparator). The corresponding risk ratio was 1.45 and odds ratio was 3.99. A two-sided Fisher's exact test gave **p = 0.036**. The result is a promising historical-control signal, not confirmatory evidence of efficacy: the pilot had no concurrent vehicle group, and treatment was not randomized against the comparator within the same experiment.

## Results by group

| Group | Resilient | Susceptible / other | Resilience proportion |
|---|---:|---:|---:|
| Compound-2-treated, defeated (pilot) | 17/20 | 3/20 | 85.0% |
| Untreated, defeated (Willmore et al. 2022) | 44/75 | 31/75 | 58.7% |
| Non-defeated controls (Willmore et al. 2022) | Not classified as resilient | 26/26 labeled control | Not applicable |

The non-defeated cohort is a behavioral reference group, not a defeated-animal resilience comparator. Its 26 animals were retained as the published `control` category and were not pooled with either defeated group.

## Statistical comparison

The prespecified comparison for this summary is the proportion labeled resilient in Compound-2-treated defeated mice versus untreated defeated historical controls. The 2 × 2 table was:

| | Resilient | Susceptible |
|---|---:|---:|
| Compound-2 pilot | 17 | 3 |
| Historical defeated comparator | 44 | 31 |

A **two-sided Fisher's exact test** was used because the pilot sample is small and one cell contains only three animals.

- **Absolute risk difference:** +26.3 percentage points (85.0% − 58.7%); Newcombe-Wilson 95% CI: +2.8 to +41.3 percentage points.
- **Risk ratio:** 1.45; 95% CI: 1.11 to 1.89.
- **Odds ratio:** 3.99; 95% CI: 1.08 to 14.81.
- **Fisher's exact test:** p = 0.036 (two-sided).

These are unadjusted estimates. The p-value is nominal and does not account for historical-cohort differences, study/batch effects, or any multiplicity from other endpoints or analyses. The confidence intervals quantify sampling uncertainty under the comparison model; they do not capture systematic bias from using a historical comparator.

**Comparator-label audit:** The supplied historical defeated file contains 16/75 animals whose released `resilience` label does not agree with a mechanical reclassification using `SI_ratio >= 1` as resilient. The primary analysis above intentionally uses the published labels, as specified for the comparator, rather than overwriting them. This discrepancy should be reconciled against the source publication/data dictionary before relying on the estimate. The Compound-2 pilot's supplied labels agree with the SI ratio threshold for all 20 animals.

## Limitations

1. **No concurrent vehicle group.** The pilot is single-arm. The historical untreated cohort cannot control for contemporaneous differences in husbandry, defeat severity, experimenter, apparatus calibration, scoring, cohort composition, or other batch effects.
2. **Non-randomized cross-study comparison.** The observed difference cannot be attributed uniquely to Compound-2. Even though the comparator used the same SI apparatus, shared apparatus does not establish full protocol or batch comparability.
3. **Small pilot sample.** With 20 treated animals, the estimate is imprecise; the odds-ratio confidence interval is particularly wide.
4. **Historical-label inconsistency.** Sixteen historical defeated animals have a published label that conflicts with the supplied SI ratio threshold. The reason is unknown from these files. The published labels were retained for the primary comparison, but the discrepancy may materially affect the estimated effect.
5. **Single behavioral endpoint and time point.** The result describes SI classification on the day after the 10-day defeat protocol. It does not establish durability, mechanism, or efficacy on other behavioral or physiological outcomes.
6. **Prophylactic exposure only.** Compound-2 was administered before and throughout defeat. These data do not address treatment after traumatic stress exposure.

## Recommended next step

Advance to a **randomized, contemporaneous, vehicle-controlled confirmatory study** using the same chronic social defeat and SI protocol. Randomize animals to Compound-2 or vehicle, balance relevant experimental factors (including cage, cohort, and testing batch), blind behavioral scoring, and prespecify SI ratio ≥ 1 as the resilience rule and the primary analysis. Power the study using a conservative effect smaller than the pilot's 26.3-percentage-point historical difference, and report both the continuous SI ratio and the binary resilience outcome.

Before finalizing the design assumptions, reconcile the 16 historical comparator label/threshold discrepancies with the original Willmore et al. source data or data dictionary. Treat the present finding as hypothesis-generating; the next study should determine whether Compound-2 increases resilience relative to a concurrent vehicle control.
