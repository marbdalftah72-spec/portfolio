# ELE261 Workbench — Industrial Defect Detection

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)

Automated industrial defect detection workbench (ELE 261): image
processing, dataset protocol, preprocessing, and unified evaluation.

- Repository: https://github.com/marbdalftah72-spec/ele261-workbench
- Live site: https://marbdalftah72-spec.github.io/ele261-workbench/

## What the workbench covers

- Image-processing pipeline for industrial inspection, including
  CLAHE and Gaussian preprocessing.
- A documented dataset protocol, with the dataset decision recorded
  in the repository (`dataset_decision.md`).
- A unified evaluation protocol: thresholds are tuned on validation
  data only, and the final test split is opened once.
- Dependency-free evaluation metrics in `src/evaluation_metrics.py`
  (confusion matrix, precision/recall/F1, ROC-AUC, average precision,
  Dice/IoU, F1-threshold selection) with a `unittest` suite in
  `tests/test_evaluation_metrics.py`.

## Read more in the repository

- Architecture: `docs/architecture.md`
- Model card and reproducibility: `docs/model-card-and-reproducibility.md`
- Evaluation metrics guide: `docs/evaluation_metrics_guide.md`
- Citation metadata: `CITATION.cff` (GitHub renders a
  "Cite this repository" widget from it)
- Third-party notices: `THIRD_PARTY_NOTICES.md`

Topics: computer vision, image processing, defect detection,
anomaly detection, industrial inspection, OpenCV, Python.
