# Erratum: Phase 20 dataset card

The dataset card says artwork, identifiable faces and readable plates were
excluded. At least six images do not meet that rule.

| Image (in images/) | Split | Label | Prediction | Reason |
|---|---|---|---|---|
| 601a9a1ae07752391e6266a2dd057cc2ed9676e7.jpg | val | rain | rain | number plate |
| 0b51eda02728fa6f53df4865e7ab34884fd3a2c3.jpg | val | cloudy | rain | visible faces |
| 78f7abf3d8d571d8090693e3d539300f95755449.jpg | test | rain | rain | painting |
| 54ab170bc6976f4ba623631446cf34be658d01e4.jpg | test | clear | clear | visible faces |
| 3036f7f853e8bfb7f8adbd85198c5e31a6a9e739.jpg | test | clear | cloudy | visible faces |
| 8e1e351332433d8c1cb1d3eabc5a68e261e6c3b1.jpg | test | clear | rain | visible face |

The remaining images have not been fully re-checked against these rules.

## Sensitivity check (after the fact, not a new held-out result)

| Split | Published accuracy / macro-F1 | Without the six images |
|---|---|---|
| val | 0.740 / 0.752 (n=127) | 0.744 / 0.753 (n=125) |
| test | 0.658 / 0.657 (n=190) | 0.661 / 0.660 (n=186) |

Computed by dropping these rows from the Phase 20 prediction files. Prompt
selection was not rerun. The frozen manifest and results are unchanged.
