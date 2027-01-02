# Prompts

The five fixed prompts used:

- rain: a photo taken in rainy weather.
- fog: a photo taken in foggy weather.
- clear: a photo taken in clear weather.
- cloudy: a photo taken in cloudy weather.
- snow: a photo taken in snowy weather.

Chosen on the validation split (macro-F1, then accuracy) from three prompt sets
and their ensemble. All sets are in results/phase20/frozen_config.json.

Validation metrics depend on this selection and are not an independent estimate
of generalisation. The test split was not used for prompt selection.
