# Case study: zero-shot weather classification

**Status:** local portfolio demo. Not commercially validated or cleared.

**Correction:** some images do not meet the dataset card's exclusion rules.
See docs/phase23/ERRATUM.md.

More: docs/phase23/ (weights, failure analysis, reliability, architecture, prompts).

**Task:** label images as rain, fog, clear, cloudy or snow without training.

**Approach:** PE-Core-B-16. Prompts chosen on 127 validation images,
then scored once on 190 test images from Wikimedia Commons.

**Result:** accuracy 0.658, macro-F1 0.657 (validation: 0.740, 0.752).

**Finding:** all rain images were found, but only half of the rain
predictions were correct. Many cloudy and clear images were missed.

**Limits:** small set, one reviewer, label rules refined during review,
near-duplicates not checked.

Details and image credits are in docs/phase20/.
Images and model weights are not included.

## Reproduce

`split_manifest.csv` lists each image's label, split, SHA-256 and source page.
Download the images to the listed paths and check their hashes (files on
Commons can change). Set WEATHER_DATA to that folder, which must also hold
the manifest. Versions and hardware are in results/phase20/test.json.

The test set was already scored. To rerun it, move results/phase20/test.json
elsewhere first; this repeats the evaluation and is not a new held-out test.

## Rights

© 2026 Ivy To. Code and text are shared for portfolio review; all rights
reserved. Contact me before reusing them. Dataset images, model weights and
third-party software keep their own licences (dataset and weights: see docs/).
