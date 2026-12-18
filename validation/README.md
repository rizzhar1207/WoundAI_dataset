# Validation reports

These reports document structural checks on the locally prepared dataset:
- Image/label matching.
- YOLO annotation format and bounds.
- Group split separation and known patient-ID limitations.

A PASS means structural checks passed on the preparation copy. It does not establish annotation correctness, patient-level independence for sources without case IDs, clinical validity, or that the dataset binaries are present in this repository.

Visual review remains necessary for flagged tiny foreground annotations and derivative-image candidates.