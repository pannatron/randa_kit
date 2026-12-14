#!/usr/bin/env python3
"""
Cut pieces out of one photo using boxes written in a JSON file (for example every slab in a group photo).
An AI with vision looks at the photo, writes the boxes, runs this, then checks contact_sheet.jpg.

  python3 crop_boxes.py photo.jpg boxes.json out_dir/ [--card-only]

boxes.json:
  {"boxes": [
     {"name": "01_mew_ex", "box": [x1, y1, x2, y2]},                  # plain rectangle, in photo pixels
     {"name": "02_cd_charizard", "quad": [[x,y],[x,y],[x,y],[x,y]]}   # 4 corners (TL, TR, BR, BL) for a tilted slab
  ]}

--card-only keeps the card window of a PSA slab (drops the label at the top), as a rough cut.
Writes {name}.png for each box and contact_sheet.jpg with every piece and its name.
Needs: pip install opencv-python-headless numpy
"""
import argparse, json, os
import cv2
import numpy as np


def cut(img, item):
    if "quad" in item:
        q = np.float32(item["quad"])
        w = int(max(np.linalg.norm(q[1] - q[0]), np.linalg.norm(q[2] - q[3])))
        h = int(max(np.linalg.norm(q[3] - q[0]), np.linalg.norm(q[2] - q[1])))
        M = cv2.getPerspectiveTransform(q, np.float32([[0, 0], [w - 1, 0], [w - 1, h - 1], [0, h - 1]]))
        return cv2.warpPerspective(img, M, (w, h), flags=cv2.INTER_CUBIC)
    x1, y1, x2, y2 = [int(v) for v in item["box"]]
    H, W = img.shape[:2]
    return img[max(0, y1):min(H, y2), max(0, x1):min(W, x2)]


def card_window(slab):
    # PSA slab: label band is the top ~24%, the card sits below with a thin clear border.
    h, w = slab.shape[:2]
    return slab[int(h * 0.255):int(h * 0.965), int(w * 0.075):int(w * 0.925)]


def contact_sheet(pieces, cell=260):
    cols = min(6, len(pieces)) or 1
    rows = (len(pieces) + cols - 1) // cols
    sheet = np.full((rows * (cell + 30), cols * cell, 3), 30, np.uint8)
    for i, (name, im) in enumerate(pieces):
        s = min((cell - 10) / im.shape[1], (cell - 10) / im.shape[0])
        t = cv2.resize(im, (max(1, int(im.shape[1] * s)), max(1, int(im.shape[0] * s))), interpolation=cv2.INTER_AREA)
        r, c = divmod(i, cols)
        y, x = r * (cell + 30) + 5, c * cell + (cell - t.shape[1]) // 2
        sheet[y:y + t.shape[0], x:x + t.shape[1]] = t
        cv2.putText(sheet, name[:28], (c * cell + 6, r * (cell + 30) + cell + 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
    return sheet


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("photo"); ap.add_argument("boxes"); ap.add_argument("out")
    ap.add_argument("--card-only", action="store_true")
    a = ap.parse_args()
    img = cv2.imread(a.photo)
    if img is None:
        raise SystemExit(f"cannot read {a.photo}")
    items = json.load(open(a.boxes, encoding="utf-8"))["boxes"]
    os.makedirs(a.out, exist_ok=True)
    pieces = []
    for it in items:
        im = cut(img, it)
        if a.card_only:
            im = card_window(im)
        cv2.imwrite(os.path.join(a.out, f"{it['name']}.png"), im)
        pieces.append((it["name"], im))
    cv2.imwrite(os.path.join(a.out, "contact_sheet.jpg"), contact_sheet(pieces), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print(f"cut {len(pieces)} pieces -> {a.out} (check contact_sheet.jpg)")


if __name__ == "__main__":
    main()
