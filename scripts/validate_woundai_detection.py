#!/usr/bin/env python3
"""Validate a prepared WoundAI YOLO detection dataset.

Usage:
    py scripts/validate_woundai_detection.py "D:/Zetheta/WoundAI_dataset"

Dependency:
    py -m pip install pillow
"""
from __future__ import annotations
import argparse, hashlib, sys
from pathlib import Path
try:
    from PIL import Image
except ImportError:
    print("Install Pillow first: py -m pip install pillow")
    sys.exit(2)

IMAGE_EXTS={".jpg",".jpeg",".png",".bmp",".tif",".tiff",".webp"}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("dataset_root", nargs="?", default=".", help="Folder containing detection/, metadata/, validation/")
    root=Path(ap.parse_args().dataset_root).expanduser().resolve()
    issues=[]; totals={"images":0,"labels":0,"boxes":0,"empty_labels":0}; split_counts={}
    hashes={}
    for split in ("train","val","test"):
        idir=root/"detection"/"images"/split
        ldir=root/"detection"/"labels"/split
        if not idir.is_dir() or not ldir.is_dir():
            issues.append(f"ERROR {split}: missing images or labels folder"); continue
        images=[p for p in idir.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS]
        labels=list(ldir.glob("*.txt")); image_stems={p.stem for p in images}; label_stems={p.stem for p in labels}
        for stem in sorted(image_stems-label_stems): issues.append(f"ERROR {split}: missing label for {stem}")
        for stem in sorted(label_stems-image_stems): issues.append(f"ERROR {split}: orphan label {stem}")
        split_counts[split]=len(images); totals["images"]+=len(images); totals["labels"]+=len(labels); hashes[split]=set()
        for image in images:
            try:
                with Image.open(image) as im: im.verify()
                with Image.open(image) as im: width,height=im.size
                hashes[split].add(hashlib.sha256(image.read_bytes()).hexdigest())
            except Exception as exc:
                issues.append(f"ERROR unreadable image {image}: {exc}"); continue
            label=ldir/(image.stem+".txt")
            if not label.exists(): continue
            try:
                lines=label.read_text(encoding="utf-8-sig").splitlines()
                if not any(line.strip() for line in lines): totals["empty_labels"]+=1
                for line_no,line in enumerate(lines,1):
                    if not line.strip(): continue
                    values=line.split()
                    if len(values)!=5: issues.append(f"ERROR {label}:{line_no}: expected 5 values"); continue
                    try: cls,xc,yc,bw,bh=map(float,values)
                    except ValueError: issues.append(f"ERROR {label}:{line_no}: non-numeric"); continue
                    if cls!=0 or not (0<=xc<=1 and 0<=yc<=1 and 0<bw<=1 and 0<bh<=1):
                        issues.append(f"ERROR {label}:{line_no}: invalid class/coordinates"); continue
                    if xc-bw/2 < -1e-6 or yc-bh/2 < -1e-6 or xc+bw/2 > 1+1e-6 or yc+bh/2 > 1+1e-6:
                        issues.append(f"ERROR {label}:{line_no}: box outside image"); continue
                    totals["boxes"]+=1
            except Exception as exc: issues.append(f"ERROR cannot read {label}: {exc}")
    for a,b in (("train","val"),("train","test"),("val","test")):
        overlap=hashes.get(a,set()) & hashes.get(b,set())
        if overlap: issues.append(f"ERROR exact duplicate image hashes across {a}/{b}: {len(overlap)}")
    errors=sum(x.startswith("ERROR") for x in issues)
    report=[ "WoundAI detection validation", "============================", f"Dataset root: {root}",
        f"Images: {totals['images']}", f"Label files: {totals['labels']}", f"Boxes: {totals['boxes']}",
        f"Empty labels: {totals['empty_labels']}", f"Split counts: {split_counts}", f"Errors: {errors}",
        "Issues:", *(issues or ["None"]) ]
    out=root/"validation"/"local_validation_report.txt"; out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("\n".join(report),encoding="utf-8")
    print("\n".join(report)); sys.exit(1 if errors else 0)

if __name__=="__main__": main()
