# Failure analysis (validation images, n=127)

Condition annotations were AI-assisted, one pass; no human spot-check is
recorded.

## Cloudy scenes called rain (original labels)
Wet ground: 12 of 14. Dry ground: 7 of 24. A Fisher exact test indicated an
association (p about 0.002). The analysis is exploratory and observational. It
does not show that wet ground causes rain predictions.

## Ablations
Five configurations were tried one at a time: two resize modes and three prompt
changes. None improved on the baseline clearly enough to replace it.
Combinations were not searched.

## Validation to test
- Clear recall fell from 0.87 to 0.44.
- Snow recall fell from 1.00 to 0.77.
- This indicates limited stability across these splits. The experiments do not
  show whether dataset composition, annotation quality, environmental variation
  or model limits caused it.

## Label sensitivity (diagnostic only)
16 of 38 cloudy validation labels changed on review. The reviewer could see
model predictions, which may have influenced the review. Only cloudy validation
labels were reconsidered. These are not unbiased or replacement results.

| Labels | Accuracy | Macro-F1 |
|---|---|---|
| original (frozen) | 0.740 | 0.752 |
| reviewed | 0.819 | 0.804 |
| stricter variant | 0.819 | 0.815 |

Do not treat a rain prediction on its own as evidence of rain.
