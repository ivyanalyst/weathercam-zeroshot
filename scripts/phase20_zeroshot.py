import csv, hashlib, json, os, platform, random, sys
from importlib.metadata import version
from pathlib import Path
import numpy as np, torch, open_clip
from PIL import Image, ImageOps

SEED = 0
CLASSES = ["rain", "fog", "clear", "cloudy", "snow"]
DATA = Path(os.environ["WEATHER_DATA"])
MANIFEST = DATA / "split_manifest.csv"
MANIFEST_SHA = "06f7b1453d2e9333a882c017bceb6a1886aa874d74a9117107b4e2863e88abe5"
WEIGHTS = Path("../models/pe-core-b16/open_clip_model.safetensors")
OUT = Path("results/phase20")
MODEL = "PE-Core-B-16"

# Fixed before any validation score is seen. Order follows CLASSES.
PROMPTS = {
  "plain": ["a photo of rain.", "a photo of fog.", "a photo of a clear sky.",
            "a photo of a cloudy sky.", "a photo of snow."],
  "weather": [f"a photo taken in {w} weather." for w in
              ["rainy", "foggy", "clear", "cloudy", "snowy"]],
  "rules": ["a scene with rain actively falling.",
            "a scene where fog or mist reduces visibility.",
            "a sunny scene with blue sky.",
            "a scene under a sky mostly covered by clouds.",
            "a scene with falling snow or ground covered in snow."],
}

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def pick(row, names):
    for n in names:
        if n in row:
            return n
    sys.exit(f"None of columns {names} found. Columns: {list(row)}")

def rows_for(split):
    assert sha(MANIFEST) == MANIFEST_SHA, "manifest changed"
    rows = list(csv.DictReader(open(MANIFEST, newline="", encoding="utf-8-sig")))
    p = pick(rows[0], ["path", "file", "filename", "local_path", "image"])
    l = pick(rows[0], ["label", "class", "weather"])
    s = pick(rows[0], ["split"])
    index = {}
    for f in DATA.rglob("*"):
        index.setdefault(f.name, []).append(f)
    out = []
    for r in rows:
        if r[s] != split:
            continue
        f = DATA / r[p]
        if not f.is_file():
            hits = index.get(Path(r[p]).name, [])
            assert len(hits) == 1, f"missing or ambiguous: {r[p]}"
            f = hits[0]
        assert r[l] in CLASSES, f"unknown label: {r[l]}"
        out.append((r[p], f, CLASSES.index(r[l])))
    assert len(out) == {"val": 127, "test": 190}[split], f"{split}: {len(out)}"
    return out

def load():
    cfg = open_clip.get_pretrained_cfg(MODEL, "meta")
    pp = dict(image_mean=cfg["mean"], image_std=cfg["std"],
              image_resize_mode=cfg.get("resize_mode", "squash"),
              image_interpolation=cfg.get("interpolation", "bicubic"))
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model, _, tf = open_clip.create_model_and_transforms(
        MODEL, pretrained=str(WEIGHTS), device=dev, **pp)
    return model.eval(), tf, open_clip.get_tokenizer(MODEL), dev, pp

@torch.no_grad()
def image_features(model, tf, dev, items):
    feats = []
    for _, f, _ in items:
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        v = model.encode_image(tf(im).unsqueeze(0).to(dev))
        feats.append(torch.nn.functional.normalize(v, dim=-1))
    return torch.cat(feats)

@torch.no_grad()
def text_features(model, tok, dev, name):
    names = list(PROMPTS) if name == "ensemble" else [name]
    t = sum(torch.nn.functional.normalize(
        model.encode_text(tok(PROMPTS[n]).to(dev)), dim=-1) for n in names)
    return torch.nn.functional.normalize(t, dim=-1)

def metrics(y, pred):
    cm = np.zeros((5, 5), int)
    for a, b in zip(y, pred):
        cm[a, b] += 1
    per = {}
    for i, c in enumerate(CLASSES):
        tp, n, m = cm[i, i], cm[i].sum(), cm[:, i].sum()
        per[c] = dict(precision=float(tp / m) if m else 0.0,
                      recall=float(tp / n), f1=float(2 * tp / (n + m)),
                      support=int(n))
    return dict(accuracy=float(np.trace(cm) / cm.sum()),
                macro_f1=float(np.mean([v["f1"] for v in per.values()])),
                per_class=per, confusion_rows_true=cm.tolist())

def environment(dev):
    cpu = platform.processor()
    info = Path("/proc/cpuinfo")
    if info.exists():
        cpu = next((x.split(":", 1)[1].strip() for x in info.read_text().splitlines()
                    if x.startswith("model name")), cpu)
    return dict(python=platform.python_version(), os=platform.platform(), cpu=cpu,
                gpu=torch.cuda.get_device_name(0) if dev == "cuda" else None,
                cuda=torch.version.cuda,
                packages={p: version(p) for p in
                          ["torch", "open_clip_torch", "numpy", "pillow", "safetensors"]})

def main(split):
    random.seed(SEED); np.random.seed(SEED); torch.manual_seed(SEED)
    OUT.mkdir(parents=True, exist_ok=True)
    result = OUT / f"{split}.json"
    frozen = OUT / "frozen_config.json"
    hashes = dict(manifest=MANIFEST_SHA, weights=sha(WEIGHTS), script=sha(__file__))
    if split == "test":
        assert not result.exists(), "test already scored"
        conf = json.loads(frozen.read_text())
        assert conf["hashes"] == hashes, "files changed since validation"
    items = rows_for(split)
    model, tf, tok, dev, pp = load()
    X = image_features(model, tf, dev, items)
    y = [i[2] for i in items]
    names = [conf["prompt_set"]] if split == "test" else [*PROMPTS, "ensemble"]
    scores, preds = {}, {}
    for n in names:
        preds[n] = (X @ text_features(model, tok, dev, n).T).argmax(1).tolist()
        scores[n] = metrics(y, preds[n])
        print(n, f"acc={scores[n]['accuracy']:.4f} macroF1={scores[n]['macro_f1']:.4f}")
    best = max(names, key=lambda n: (scores[n]["macro_f1"], scores[n]["accuracy"]))
    if split == "val":
        frozen.write_text(json.dumps(dict(model=MODEL, prompt_set=best, prompts=PROMPTS,
            selection="val macro-F1, then accuracy", seed=SEED,
            preprocess=pp, hashes=hashes), indent=2))
    result.write_text(json.dumps(dict(command=sys.argv, chosen=best, scores=scores,
        environment=environment(dev), hashes=hashes), indent=2))
    with open(OUT / f"{split}_predictions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["path", "label", "prediction"])
        for (p, _, t), q in zip(items, preds[best]):
            w.writerow([p, CLASSES[t], CLASSES[q]])
    print("chosen:", best)
    print(json.dumps(scores[best], indent=2))

assert sys.argv[1] in ("val", "test")
main(sys.argv[1])
