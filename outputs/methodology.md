# Proposed Experimental Methodology

This is a conditional protocol, not a claim that an appropriate labelled dataset already exists.

## Research question
Can behavioural-dynamics features distinguish documented human mouse traces from documented automated or synthetically generated traces under participant-independent evaluation, and how stable are explanations across devices/tasks?

## Hypotheses
- H1: models using temporal and trajectory features outperform a position-only baseline on a held-out-participant test set.
- H2: an anomaly detector trained only on documented human traces detects documented automated/synthetic traces at a pre-specified false-positive operating point.
- H3: performance and feature attributions vary across device/task strata, so aggregate results alone are insufficient.

## Dataset and labels
Screen candidate records manually against their preserved landing pages before inclusion. Candidate URLs: not reported.
Use only datasets with documented licence, event schema, and labels. If no direct automation label exists, create a separate, versioned experimental corpus: recruit/consent participants for human traces and generate automation traces with declared scripts/settings. Label `human`, `documented automation`, and optionally `synthetic generator family`; never call unlabeled traces mouse jigglers. Keep provenance at trace/session level.

## Features and models
Derive timestamps, Δx/Δy, speed, acceleration, jerk, direction changes, curvature, pauses, displacement, click/scroll timing when available, spectral/periodicity summaries, and sequence-length statistics. Fit preprocessing only on training data.
Baselines: majority class, position-only logistic regression, and simple periodicity threshold. ML: logistic regression, random forest, gradient boosting/SVM where justified. Anomaly detection: Isolation Forest, One-Class SVM, and robust distance baseline trained on human data only. Deep sequence models: 1D CNN, GRU/LSTM, or Transformer only if sample size supports a held-out validation set and compute budget; compare against the simpler baselines.

## Design, validation, and explanation
Split by participant; additionally hold out entire sessions and generator families where applicable. Use grouped cross-validation for model selection, a locked final test set, and a device/task-stratified analysis. Ablate temporal, kinematic, periodicity, and click-context feature groups. Report macro-F1, per-class precision/recall, AUROC and AUPRC where meaningful, false-positive rate at fixed recall, calibration, confusion matrices, and latency. Use bootstrap confidence intervals and paired, grouped resampling/permutation tests for model comparisons. Explain tree/linear models with held-out permutation importance or SHAP; audit explanation stability and never treat an explanation as causal.

## Limitations and safeguards
Results will concern the sampled hardware, tasks, generators, and consented population. Adaptive automation may evade detectors; false positives can harm users. Avoid productivity or misconduct determinations, minimize behavioural-biometric retention, and document privacy/consent, exclusions, code, versions, seeds, and source links.
