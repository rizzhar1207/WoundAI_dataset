# WoundAI Dataset

Repository scaffold and preparation documentation for the WoundAI computer-vision project.

> **Repository status:** documentation, schemas, summaries, validation reports and helper scripts are committed. The 6,533-image detection payload and source segmentation image/mask payloads have **not** been uploaded to this public repository. They require an approved binary transfer route (Git LFS or controlled storage) and licence/privacy review first.

## Project tasks

1. **Wound detection (priority):** YOLO object detection, one class: `wound` (class ID 0).
2. **Tissue segmentation:** preserved separately; do not mix incompatible taxonomies.
3. **Clinical assessment:** future work requiring clinician-confirmed annotations.
4. **Healing monitoring:** future longitudinal work requiring patient-level follow-up.

## Repository layout

```text
WoundAI_dataset/
├── detection/
│   ├── images/{train,val,test}/       # binary data not uploaded yet
│   ├── labels/{train,val,test}/       # binary/text label payload not uploaded yet
│   ├── data.yaml
│   └── README.md
├── segmentation/
│   ├── LUTSeg/                        # source dataset not uploaded
│   ├── WoundTissue/                   # source dataset not uploaded
│   └── additional_datasets/           # source datasets not uploaded
├── metadata/
│   ├── class_schema.json
│   ├── tissue_class_schema.json
│   ├── dataset_statistics.json
│   ├── source_dataset_summary.csv
│   ├── doctor_criteria_mapping.csv
│   └── licence_summary.md
├── validation/
│   ├── image_label_matching_report.txt
│   ├── annotation_validation_report.txt
│   └── split_leakage_report.txt
├── scripts/
│   ├── validate_woundai_detection.py
│   └── install_woundai_dataset.ps1
├── configs/
└── README.md
```

## Detection dataset summary (prepared locally)

| Split | Images | Percentage |
|---|---:|---:|
| Train | 4,576 | 70.04% |
| Validation | 979 | 14.99% |
| Test | 978 | 14.97% |
| **Total** | **6,533** | **100%** |

- Positive images: 3,776
- Explicit normal negatives: 2,757
- Valid bounding boxes: 5,027
- Images with more than one box: 958
- Exact duplicate images removed: 211
- Empty-mask images excluded: 23
- FUSeg official unlabelled test images held out: 200

These are preparation-report figures, not evidence that the binary payload has been uploaded here. See `metadata/dataset_statistics.json` and the validation reports.

## Data storage and licences

Large image/mask payloads are not committed as ordinary Git blobs. `.gitattributes` contains Git LFS tracking rules, but the LFS objects are not present in this repository yet.

Before uploading any source images publicly, verify redistribution rights for each dataset and the privacy/de-identification status. WoundTissue is marked CC BY-NC-SA 4.0 in the supplied materials; it is restricted to non-commercial use unless separate permission is obtained. Uploaded FUSeg, Medetec and Lower Limb & Feet archives did not contain clear licence terms. See `metadata/licence_summary.md`.

## Annotation policy

- Detection uses exactly one class: `0: wound`.
- Convert a mask to a detection box only when it genuinely represents the wound boundary.
- Do not convert binary wound masks into tissue labels.
- Keep incompatible segmentation taxonomies separate.
- Normal images use empty YOLO label files.
- Available patient groups were used for LUTSeg only. Other sources lack patient IDs; visual grouping cannot guarantee patient-level independence.

## Install and validate locally

The dataset installer expects the 12 prepared ZIP parts in:
`D:\\Zetheta\\WoundAI\\WoundAI_Combined_Dataset_Parts`

Run from PowerShell:
```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\\scripts\\install_woundai_dataset.ps1
```

Validate an extracted dataset:
```powershell
py scripts/validate_woundai_detection.py "D:/Zetheta/WoundAI/WoundAI_Combined_Dataset"
```

## YOLO11n training

After the dataset images and labels have been transferred and extracted:
```powershell
yolo detect train model=yolo11n.pt data="D:/Zetheta/WoundAI/WoundAI_Combined_Dataset/detection/data.yaml" imgsz=640 epochs=100 batch=4 device=0 workers=4 patience=20 project="D:/Zetheta/WoundAI/runs/woundai" name=yolo11n_combined
```

Evaluate only after model selection is complete:
```powershell
yolo detect val model="D:/Zetheta/WoundAI/runs/woundai/yolo11n_combined/weights/best.pt" data="D:/Zetheta/WoundAI/WoundAI_Combined_Dataset/detection/data.yaml" split=test imgsz=640 device=0
```

Dataset preparation is not clinical validation. Visually review flagged annotations before interpreting model results.
