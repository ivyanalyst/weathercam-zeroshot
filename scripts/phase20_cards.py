import csv, hashlib, json, os
from collections import Counter
from pathlib import Path

DATA = Path(os.environ["WEATHER_DATA"])
RES, OUT = Path("results/phase20"), Path("docs/phase20")
OUT.mkdir(parents=True, exist_ok=True)
M = DATA / "split_manifest.csv"
rows = list(csv.DictReader(open(M, newline="", encoding="utf-8-sig")))
test = json.loads((RES / "test.json").read_text())
val = json.loads((RES / "val.json").read_text())
conf = json.loads((RES / "frozen_config.json").read_text())

bad = [r["file"] for r in rows if not (DATA / r["file"]).is_file()
       or hashlib.sha256((DATA / r["file"]).read_bytes()).hexdigest() != r["sha256"]]
overlap = ({r["author"] for r in rows if r["split"] == "val"}
           & {r["author"] for r in rows if r["split"] == "test"})
dups = len(rows) - len({r["sha256"] for r in rows})
print("hash mismatches:", len(bad), "| shared authors:", len(overlap), "| duplicate hashes:", dups)
assert not bad and not overlap and not dups, "fix before writing cards"

lic = Counter(r["license"] for r in rows)
split = Counter((r["split"], r["label"]) for r in rows)
classes = ["rain", "fog", "clear", "cloudy", "snow"]

d = ["# Dataset card: Phase 20 weather set", "",
     f"{len(rows)} Wikimedia Commons images (search and categories). CC0, public domain and CC BY only.",
     "Labelled and reviewed by one reviewer.", f"Manifest SHA-256: `{conf['hashes']['manifest']}`", "",
     "| Class | val | test |", "|---|---|---|"]
d += [f"| {c} | {split['val', c]} | {split['test', c]} |" for c in classes]
d += ["", "No author name appears in both splits.", "",
      "## Licences"] + [f"- {k}: {v}" for k, v in sorted(lic.items())]
d += ["", "## Label rules (first that applies; unclear = reject)",
      "1. Falling snow = snow", "2. Active rainfall = rain (wet ground alone excluded)",
      "3. Fog or mist clearly reducing visibility = fog (faint haze excluded)",
      "4. Snow covering much of road or scene = snow", "5. Sky mostly cloud = cloudy",
      "6. Blue sky or direct sun = clear", "",
      "Also excluded: artwork, maps, identifiable faces, readable plates, unclear source.", "",
      "## Limits", "- Small set, single reviewer.",
      "- The label rules were refined during review.",
      "- Commons licence tags and photo origin are not guaranteed.",
      "- Duplicates removed by file hash only; near-duplicates not checked.", "",
      "Per-image credits: ATTRIBUTION.md"]
(OUT / "DATASET_CARD.md").write_text("\n".join(d) + "\n", encoding="utf-8")

s = test["scores"][test["chosen"]]
e = test["environment"]
m = ["# Model card: zero-shot weather classification", "",
     "Status: local portfolio demo. Not commercial clearance.",
     f"Model: {conf['model']}, no training. Weights SHA-256: `{conf['hashes']['weights']}`",
     "Weight terms: see configs/commercial_manifest.yaml.", "",
     "## Method",
     f"Prompt set `{conf['prompt_set']}`, chosen on validation ({conf['selection']}); test scored once.",
     f"Prompts: {conf['prompts'][conf['prompt_set']]}",
     f"Preprocessing: `{conf['preprocess']}`. Seed: {conf['seed']}.", "",
     "## Results",
     "| Split | Accuracy | Macro-F1 |", "|---|---|---|"]
for name, r in (("val (used for selection)", val), ("test", test)):
    x = r["scores"][r["chosen"]]
    m.append(f"| {name} | {x['accuracy']:.3f} | {x['macro_f1']:.3f} |")
m += ["", "| Class | Precision | Recall | F1 | n |", "|---|---|---|---|---|"]
for c, v in s["per_class"].items():
    m.append(f"| {c} | {v['precision']:.2f} | {v['recall']:.2f} | {v['f1']:.2f} | {v['support']} |")
m += ["", f"Confusion (rows true, order {classes}): `{s['confusion_rows_true']}`", "",
      "## Limits",
      "- Over-predicts rain; recall is low for cloudy and clear.",
      "- Small test set; not evaluated on fixed road or CCTV cameras as a separate group.",
      "- Data limits: see DATASET_CARD.md.", "",
      "## Reproduce",
      "Set WEATHER_DATA and HF_HUB_OFFLINE=1, then run scripts/phase20_zeroshot.py val, then test.",
      "The script refuses to re-score test while results/phase20/test.json exists.", "",
      f"Environment: `{e}`"]
(OUT / "MODEL_CARD.md").write_text("\n".join(m) + "\n", encoding="utf-8")

a = ["# Image attribution", "",
     "Source: Wikimedia Commons. Images are resized and normalised for inference.", ""]
for r in rows:
    url = f" ({r['license_url']})" if r["license_url"] else ""
    a.append(f"- `{r['file']}`: \"{r['title']}\" by {r['author']}, {r['license']}{url}. {r['page']}")
(OUT / "ATTRIBUTION.md").write_text("\n".join(a) + "\n", encoding="utf-8")
print("written:", OUT)
