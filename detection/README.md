# Detection

One-class Ultralytics YOLO dataset: `0 = wound`.

Expected layout:
```text
detection/
├── images/{train,val,test}/
├── labels/{train,val,test}/
└── data.yaml
```

The image and label files are **not yet uploaded**. This repository currently contains configuration and preparation documentation only. After approved binary transfer, each image must have one matching YOLO label file. Explicitly labelled normal images use empty label files.

See `../metadata/dataset_statistics.json` and `../validation/` for recorded counts and structural reports.