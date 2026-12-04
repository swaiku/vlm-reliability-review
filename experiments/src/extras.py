"""Extra analyses asked by the reviewers, from the cached model outputs only (no GPU).

Run after src.run (it reads the thresholds in results/<task>.json). Writes results/extras.json.
Usage: python -m src.extras --config configs/default.yaml
"""

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml
from PIL import Image

from . import evaluate as ev
from .models import specialist as sp
from .models import vlm
from .run import ask, load, split


def readable_boxes(text):
    """True if the answer holds a JSON list, as parse_boxes expects (empty or not)."""
    m = re.search(r"\[.*\]", text, re.S)
    if m is None:
        return False
    try:
        return isinstance(json.loads(m.group()), list)
    except json.JSONDecodeError:
        return False


def crowd_regions(coco_path):
    """{(file_name, class name): [crowd boxes x1y1x2y2]} from the COCO annotations."""
    coco = json.loads(Path(coco_path).read_text())
    names = {c["id"]: c["name"] for c in coco["categories"]}
    files = {i["id"]: i["file_name"] for i in coco["images"]}
    out = defaultdict(list)
    for a in coco["annotations"]:
        if a["iscrowd"]:
            x, y, w, h = a["bbox"]
            out[(files[a["image_id"]], names[a["category_id"]])].append((x, y, x + w, y + h))
    return out


def on_crowd(box, crowds, thr=0.5):
    """COCO rule: a detection is on a crowd region if inter / area(detection) >= thr."""
    area = (box[2] - box[0]) * (box[3] - box[1])
    for c in crowds:
        iw = min(box[2], c[2]) - max(box[0], c[0])
        ih = min(box[3], c[3]) - max(box[1], c[1])
        if area > 0 and max(0, iw) * max(0, ih) / area >= thr:
            return True
    return False


def unmatched(pred, gt, thr):
    """Predicted boxes left without a true box by the one-to-one matching of evaluate.match."""
    pairs = sorted(((ev.iou(p, g), i, j) for i, p in enumerate(pred) for j, g in enumerate(gt)), reverse=True)
    used_p, used_g = set(), set()
    for v, i, j in pairs:
        if v < thr:
            break
        if i not in used_p and j not in used_g:
            used_p.add(i)
            used_g.add(j)
    return [p for i, p in enumerate(pred) if i not in used_p]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    cfg = yaml.safe_load(Path(ap.parse_args().config).read_text())
    out, thr, res = Path(cfg["output_dir"]), cfg["iou_threshold"], {}
    det = sp.YoloWorld()
    crowds = crowd_regions("data/coco/instances_val2014.json")
    key = lambda r: (Path(r["image"]).name, r["label"])

    # localization: unreadable answers, IoU 0.75, wrong boxes on crowd regions
    tune, test = split(load(cfg["data"]["localization"]))
    texts = [ask(cfg, "localization", r) for r in test]
    v = [vlm.parse_boxes(t, Image.open(r["image"]).size, cfg["vlm"]["box_format"]) for t, r in zip(texts, test)]
    # "There is none." is a clear empty answer in words; only the rest is unreadable
    says_none = lambda t: re.search(r"\b(none|no)\b", t.lower()) is not None
    kind = ["list" if readable_boxes(t) else "none_in_words" if says_none(t) else "unreadable" for t in texts]
    res["loc_answers"] = {k: {"pos": sum(x == k and r["present"] for x, r in zip(kind, test)),
                              "neg": sum(x == k and not r["present"] for x, r in zip(kind, test))}
                          for k in ("list", "none_in_words", "unreadable")}
    res["loc_answers"]["empty_list"] = sum(x == "list" and not b for x, b in zip(kind, v))
    res["loc_answers"]["unreadable_examples"] = [t[:120] for x, t in zip(kind, texts) if x == "unreadable"][:5]
    t50 = json.loads((out / "localization.json").read_text())["specialist"]["threshold"]
    scored_tune = [det.detect(r["image"], r["label"]) for r in tune]
    scored_test = [det.detect(r["image"], r["label"]) for r in test]
    gts = [r["boxes"] for r in test]
    _, t75 = ev.best_f1(scored_tune, [r["boxes"] for r in tune], 0.75)
    res["loc_iou75"] = {"vlm": ev.box_metrics(v, gts, 0.75),
                        "yolo_retuned": [*ev.box_metrics(ev.apply_threshold(scored_test, t75), gts, 0.75), t75],
                        "yolo_t50": ev.box_metrics(ev.apply_threshold(scored_test, t50), gts, 0.75)}
    y = ev.apply_threshold(scored_test, t50)
    for who, preds in (("vlm", v), ("yolo", y)):
        wrong = [(b, r) for p, r in zip(preds, test) for b in unmatched(p, r["boxes"], thr)]
        crowd = sum(on_crowd(b, crowds.get(key(r), [])) for b, r in wrong)
        tp = sum(ev.match(p, g, thr)[0] for p, g in zip(preds, gts))
        fn = sum(len(g) for g in gts) - tp
        # COCO-style: boxes on a crowd region of the queried class are ignored, not false positives
        res[f"loc_crowd_{who}"] = {"wrong": len(wrong), "on_crowd": crowd,
                                   "f1_ignoring_crowd": ev.prf(tp, len(wrong) - crowd, fn)}

    # counting: VLM error on 10+ objects with and without a crowd region; counts from YOLO-World boxes
    rows = load(out / "predictions" / "counting.jsonl")
    big = [r for r in rows if r["count"] >= 10]
    for name, sub in (("crowd", [r for r in big if key(r) in crowds]), ("no_crowd", [r for r in big if key(r) not in crowds])):
        res[f"count_10plus_{name}"] = {"n": len(sub), **{w: ev.count_metrics([r["count"] for r in sub], [r[w] for r in sub])["mae"]
                                                         for w in ("vlm", "specialist")}}
    ctune, ctest = split(load(cfg["data"]["counting"]))
    at = lambda rs, t: [sum(s >= t for _, s in det.detect(r["image"], r["label"])) for r in rs]
    grid = [k / 100 for k in range(1, 100)]
    tc = min(grid, key=lambda t: ev.count_metrics([r["count"] for r in ctune], at(ctune, t))["mae"])
    yc, truth = at(ctest, tc), [r["count"] for r in ctest]
    res["count_yolo"] = {"threshold": tc, **ev.count_metrics(truth, yc),
                         "pos": ev.count_metrics(*zip(*[(t, p) for t, p in zip(truth, yc) if t > 0])),
                         "under10": ev.count_metrics(*zip(*[(t, p) for t, p in zip(truth, yc) if t < 10]))}

    # presence with 3 absent questions for 1 present one: every negative counts 3 times, in tuning and test
    pres = load(cfg["data"]["presence"])
    w3 = lambda rs: [r for r in rs for _ in range(1 if r["present"] else 3)]
    siglip, pthr = sp.SigLIP2(), json.loads((out / "presence.json").read_text())
    best = lambda r: max((s for _, s in det.detect(r["image"], r["label"])), default=0.0)
    for s in sorted({r["setting"] for r in pres}):
        ptune, ptest = map(w3, split([r for r in pres if r["setting"] == s]))
        truth = [r["present"] for r in ptest]
        res[f"presence_1to3_{s}"] = {"vlm": ev.presence_metrics(truth, [bool(vlm.parse_yes_no(ask(cfg, "presence", r))) for r in ptest])}
        for who, score in (("siglip", lambda r: siglip.score(r["image"], r["label"])), ("detector", best)):
            t = ev.tune_threshold([score(r) for r in ptune], [r["present"] for r in ptune])
            res[f"presence_1to3_{s}"][who] = {**ev.presence_metrics(truth, [score(r) >= t for r in ptest]), "threshold": t,
                                             "f1_balanced_threshold": ev.presence_metrics(
                                                 truth, [score(r) >= pthr[f"{'specialist' if who == 'siglip' else who}_{s}"]["threshold"]
                                                         for r in ptest])["f1"]}

    # consistency of the three VLM answers about one image and class (test queries asked in all tasks)
    yes = {key(r): vlm.parse_yes_no(ask(cfg, "presence", r)) for r in pres if r["split"] == "test"}
    cnt = {key(r): r["vlm"] for r in rows}
    trip = [(yes[key(r)], cnt[key(r)] > 0, bool(b), cnt[key(r)], len(b)) for r, b in zip(test, v) if key(r) in yes]
    res["consistency"] = {"n": len(trip), "all_agree": sum(a == c == b for a, c, b, _, _ in trip),
                          "presence_vs_count": sum(a == c for a, c, *_ in trip),
                          "presence_vs_boxes": sum(a == b for a, _, b, *_ in trip),
                          "count_eq_nboxes": sum(n == m for *_, n, m in trip)}

    (out / "extras.json").write_text(json.dumps(res, indent=2))
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
