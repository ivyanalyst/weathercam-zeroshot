# Dataset card: Phase 20 weather set

317 Wikimedia Commons images (search and categories). CC0, public domain and CC BY only.
Labelled and reviewed by one reviewer.
Manifest SHA-256: `06f7b1453d2e9333a882c017bceb6a1886aa874d74a9117107b4e2863e88abe5`

| Class | val | test |
|---|---|---|
| rain | 20 | 30 |
| fog | 26 | 40 |
| clear | 23 | 34 |
| cloudy | 38 | 56 |
| snow | 20 | 30 |

No author name appears in both splits.

## Licences
- CC BY 2.0: 97
- CC BY 2.5: 1
- CC BY 3.0: 46
- CC BY 3.0 pl: 1
- CC BY 4.0: 48
- CC0: 91
- Public domain: 33

## Label rules (first that applies; unclear = reject)
1. Falling snow = snow
2. Active rainfall = rain (wet ground alone excluded)
3. Fog or mist clearly reducing visibility = fog (faint haze excluded)
4. Snow covering much of road or scene = snow
5. Sky mostly cloud = cloudy
6. Blue sky or direct sun = clear

Also excluded: artwork, maps, identifiable faces, readable plates, unclear source.

## Limits
- Small set, single reviewer.
- The label rules were refined during review.
- Commons licence tags and photo origin are not guaranteed.
- Duplicates removed by file hash only; near-duplicates not checked.

Per-image credits: ATTRIBUTION.md
