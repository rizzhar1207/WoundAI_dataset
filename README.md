# WoundAI Dataset

This repository organizes the WoundAI computer-vision project datasets and metadata.

## Project tasks

1. **Wound detection (priority):** YOLO object detection, one class: `wound` (class ID 0).
2. **Tissue segmentation:** retained separately with the original tissue taxonomy.
3. **Clinical assessment:** future development; requires clinician-confirmed annotations.
4. **Healing monitoring:** future longitudinal development; requires patient-level follow-up records.

## Repository layout

```text
WoundAI_dataset/
├── detection/
│   ├── images/{train,val,test}/
│   ├── labels/{train,val,test}/
│   ├── data.yaml
│   └── README.md
├── segmentation/
│   ├── LUTSeg/
│   ├── WoundTissue/
│   └── additional_datasets/
├── metadata/
│   ├── dataset_manifest.csv
│   ├── split_manifest.csv
│   ├── source_dataset_summary.csv
│   ├── duplicate_report.csv
│   ├── invalid_annotations.csv
│   ├── dataset_statistics.json
│   ├── class_schema.json
│   └── licence_summary.md
├── validation/
│   ├── image_label_matching_report.txt
│   ├── annotation_validation_report.txt
│   ├── split_leakage_report.txt
│   └── visual_annotation_samples/
├── configs/
├── scripts/
└── README.md
```

## Dataset storage

Large image archives are not committed as ordinary Git blobs. Use Git LFS or an approved external dataset-storage service for binary image/mask payloads. Commit manifests, schemas, reports, scripts, configuration, and documentation here.

Do not upload data unless its licence permits redistribution. In particular, verify the source licence terms for every dataset. WoundTissue is marked CC BY-NC-SA 4.0 in the preparation records; do not use it commercially without appropriate permission.

## Annotation policy

- Detection uses exactly one class: `0: wound`.
- Convert a mask to a detection box only when it genuinely represents the wound boundary.
- Do not convert binary wound masks into tissue labels.
- Keep incompatible segmentation taxonomies separate.
- Keep normal images as negative examples with explicit empty YOLO label files.
- Do not claim patient-level split independence where patient identifiers are unavailable.

## Training

After placing the detection data in the documented layout and checking the paths in `detection/data.yaml`:

```powershell
yolo detect train model=yolo11n.pt data=detection/data.yaml imgsz=640 epochs=100 batch=4 device=0 workers=4 patience=20
```

The command is a starting configuration for an RTX 4050 Laptop GPU with 6 GB VRAM. Reduce batch size if CUDA memory is insufficient.

## Validation

Run the included validator before training:

```powershell
py scripts/validate_woundai_detection.py
```

See the metadata and validation reports for exact counts, exclusions, duplicate groups, annotation warnings, and split limitations.
