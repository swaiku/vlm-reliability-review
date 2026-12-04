"""Example figure of the paper: one test image with the true, VLM and YOLO-World boxes, from the caches.

Prints the raw VLM answers that the paper shows under the image.
Usage: python -m src.example_figure --config configs/default.yaml
"""

import argparse
import json
from pathlib import Path

import yaml
from PIL import Image, ImageDraw

from .models import specialist as sp
from .models import vlm
from .run import ask, load

IMAGE = "COCO_val2014_000000325347.jpg"
LABELS = ("backpack", "baseball glove")  # one present class, one absent class that gets a VLM box
COLORS = {"true": (40, 170, 60), "vlm": (217, 95, 2), "yolo": (27, 108, 168)}  # VLM and specialist as `cols` in main.typ
SCALE = 2  # drawn at twice the size so that thin lines stay sharp in the PDF


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", default="../paper/figures/vlm_example.png")
    cfg = yaml.safe_load(Path(ap.parse_args().config).read_text())
    out = ap.parse_args().out
    t = json.loads((Path(cfg["output_dir"]) / "localization.json").read_text())["specialist"]["threshold"]
    det = sp.YoloWorld()
    rows = {r["label"]: r for r in load(cfg["data"]["localization"]) if r["image"].endswith(IMAGE)}
    pres = {r["label"]: r for r in load(cfg["data"]["presence"]) if r["image"].endswith(IMAGE)}

    im = Image.open(rows[LABELS[0]]["image"]).convert("RGB")
    im = im.resize((im.width * SCALE, im.height * SCALE), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    box = lambda b, who, w: d.rectangle([v * SCALE for v in b], outline=COLORS[who], width=w)
    for label in LABELS:
        r = rows[label]
        for b in r["boxes"]:
            box(b, "true", 9)
        for b in vlm.parse_boxes(ask(cfg, "localization", r), Image.open(r["image"]).size, cfg["vlm"]["box_format"]):
            box(b, "vlm", 5)
        for b, s in det.detect(r["image"], r["label"]):
            if s >= t:
                box([b[0] - 4, b[1] - 4, b[2] + 4, b[3] + 4], "yolo", 5)  # drawn just outside, to stay visible
        print(label, "present" if r["present"] else "absent", r["count"],
              "| presence:", repr(ask(cfg, "presence", pres[label])) if label in pres else "-",
              "| localization:", repr(ask(cfg, "localization", r)),
              "| counting:", repr(ask(cfg, "counting", r)))
    im.save(out)


if __name__ == "__main__":
    main()
