# Metadata

This directory stores preparation summaries and class definitions.

Committed:
- `dataset_statistics.json`: split and annotation totals.
- `source_dataset_summary.csv`: source-wise counts after deduplication and split.
- `source_inventory.csv`: source tasks, available labels and limitations.
- `class_schema.json`: YOLO detector class map.
- `tissue_class_schema.json`: separate tissue mask taxonomy and ignore index.
- `doctor_criteria_mapping.csv`: mapping to the clinician's wound-assessment criteria.
- `licence_summary.md`: known licence evidence and unresolved permissions.
- `preparation_audit.txt`: provenance and preparation decisions.

The row-level combined manifests, detailed duplicate/invalid-annotation CSVs and visual review images are retained in the prepared dataset package but are not yet committed to this public repository. Add them only after checking that they contain no identifying metadata and confirming the intended access level.