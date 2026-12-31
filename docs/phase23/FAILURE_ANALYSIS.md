# Failure analysis (validation images, n=127)

Condition tags were AI-assisted, one pass; no human spot-check is recorded.

## Cloudy scenes called rain (original labels)
- Wet ground: 12 of 14. Dry ground: 7 of 24.
- Fisher exact p about 0.002, exploratory.
- This is an association. Wet ground was not changed experimentally.

## Ablations
Two resize modes and three prompt changes, one at a time, gave no clear gain.
The baseline was kept.

## Validation to test
- Clear recall fell from 0.87 to 0.44.
- Snow recall fell from 1.00 to 0.77.
- The causes are not established.

## Label sensitivity
16 of 38 cloudy validation labels changed on review. Only cloudy images were
re-reviewed, the review was not blind to predictions, and test labels were not
re-reviewed. These are not replacement results.

| Labels | Accuracy | Macro-F1 |
|---|---|---|
| original (frozen) | 0.740 | 0.752 |
| reviewed | 0.819 | 0.804 |
| stricter variant | 0.819 | 0.815 |

Do not treat a rain prediction on its own as evidence of rain.
