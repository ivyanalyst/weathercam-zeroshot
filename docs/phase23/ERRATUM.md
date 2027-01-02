# Erratum: Phase 20 dataset card

## Dataset card correction
The original card overstated the exclusion of artwork, identifiable faces and
readable vehicle number plates. The criteria were not consistently enforced, so
the card is not evidence that the dataset is free of such content.

Six examples have been identified. The remaining images have not had a complete
independent audit. Filenames are in ERRATUM_APPENDIX.md.

| No. | Split | Label | Prediction | Reason |
|---|---|---|---|---|
| 1 | val | rain | rain | readable number plate |
| 2 | val | cloudy | rain | identifiable faces |
| 3 | test | rain | rain | painting |
| 4 | test | clear | clear | identifiable faces (partly visible) |
| 5 | test | clear | cloudy | identifiable faces (partly visible) |
| 6 | test | clear | rain | identifiable face |

## Post-hoc sensitivity analysis (not an independent evaluation)

| Split | Published accuracy / macro-F1 | Without the six images |
|---|---|---|
| val | 0.740 / 0.752 (n=127) | 0.744 / 0.753 (n=125) |
| test | 0.658 / 0.657 (n=190) | 0.661 / 0.660 (n=186) |

This only measures the effect of removing the six images from the existing
prediction files. Prompt selection was not rerun. It does not establish
dataset-wide compliance or replace an audit. The frozen manifest and results
are unchanged.
