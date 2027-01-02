# Case study: zero-shot weather classification

**Status:** Local portfolio demo. Not commercially validated or cleared.

**Correction:** Some images do not meet the dataset card's exclusion rules.
See docs/phase23/ERRATUM.md.

More: docs/phase23/ (weights, failure analysis, reliability, architecture,
prompts).

**Task:** Label images as rain, fog, clear, cloudy or snow without training.

**Approach:** PE-Core-B-16 zero-shot classification. Five fixed prompts were
selected using the 127-image validation split. The frozen configuration was
evaluated on the 190-image test split.

**Result:** Test accuracy 0.658, macro-F1 0.657 (validation: 0.740, 0.752).

**Finding:** Test-set rain recall was 1.00, but rain precision was
approximately 0.50. Many cloudy and clear images were misclassified.

**Limits:** Small dataset, one reviewer, label rules refined during review,
prediction-visible label review, and no near-duplicate audit.

Details and image credits are in docs/phase20/. Images and model weights are
not included.

## Reproduce

`split_manifest.csv` lists each image's label, split, SHA-256 and source page.
Download the images to the listed paths and check their hashes (files on
Commons can change). Set `WEATHER_DATA` to that folder, which must also hold
the manifest. Versions and hardware are in `results/phase20/test.json`.

The test set has already been evaluated, and `results/phase20/test.json` is the
recorded output. To repeat the evaluation, use a separate copy of the
repository and move that file elsewhere in the copy first. A repeated
evaluation is not a new held-out test.

## Rights

© 2026 Ivy To. Code and text are shared for portfolio review; all rights
reserved. Contact me before reusing them. Dataset images, model weights and
third-party software keep their own licences (dataset and weights: see docs/).
