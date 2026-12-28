# Model card: zero-shot weather classification

Status: portfolio demo. Not commercial clearance.
Model: PE-Core-B-16, no training. Weights SHA-256: `825ee22f574a250200c9f4a1ca02f2416643251b795f80c38ba1da61c1aa40df`
Weights are not included; see their source for licence terms.

## Method
Prompt set `weather`, chosen on validation (val macro-F1, then accuracy); test scored once.
Prompts: ['a photo taken in rainy weather.', 'a photo taken in foggy weather.', 'a photo taken in clear weather.', 'a photo taken in cloudy weather.', 'a photo taken in snowy weather.']
Preprocessing: `{'image_mean': [0.5, 0.5, 0.5], 'image_std': [0.5, 0.5, 0.5], 'image_resize_mode': 'squash', 'image_interpolation': 'bilinear'}`. Seed: 0.

## Results
| Split | Accuracy | Macro-F1 |
|---|---|---|
| val (used for selection) | 0.740 | 0.752 |
| test | 0.658 | 0.657 |

| Class | Precision | Recall | F1 | n |
|---|---|---|---|---|
| rain | 0.50 | 1.00 | 0.67 | 30 |
| fog | 0.60 | 0.95 | 0.74 | 40 |
| clear | 1.00 | 0.44 | 0.61 | 34 |
| cloudy | 0.79 | 0.34 | 0.47 | 56 |
| snow | 0.82 | 0.77 | 0.79 | 30 |

Confusion (rows true, order ['rain', 'fog', 'clear', 'cloudy', 'snow']): `[[30, 0, 0, 0, 0], [0, 38, 0, 0, 2], [8, 5, 15, 5, 1], [22, 13, 0, 19, 2], [0, 7, 0, 0, 23]]`

## Limits
- Over-predicts rain; recall is low for cloudy and clear.
- Small test set; not evaluated on fixed road or CCTV cameras as a separate group.
- Data limits: see DATASET_CARD.md.

## Reproduce
Set WEATHER_DATA and HF_HUB_OFFLINE=1, then run scripts/phase20_zeroshot.py val, then test.
The script refuses to re-score test while results/phase20/test.json exists.

Environment: `{'python': '3.12.3', 'os': 'Linux-6.8.0-147-generic-x86_64-with-glibc2.39', 'cpu': 'AMD Ryzen 5 3500U with Radeon Vega Mobile Gfx', 'gpu': None, 'cuda': None, 'packages': {'torch': '2.15.0+cpu', 'open_clip_torch': '4.2.1', 'numpy': '2.5.4', 'pillow': '13.0.0', 'safetensors': '0.8.0'}}`
