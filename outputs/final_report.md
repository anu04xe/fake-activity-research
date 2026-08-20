# Final Research Investigation Report

## Research question
Investigate whether temporal, spatial, and kinematic characteristics of mouse and computer interaction can distinguish genuine human interaction from artificially generated or automated interaction.
Conduct a literature review focused on mouse dynamics, behavioral biometrics, bot detection, synthetic mouse trajectories, automated interaction, anomaly detection, and human-computer interaction behavior. The goal is to identify existing public datasets that can be reused without collecting a new dataset.
Determine whether a defensible research contribution can be made by combining existing datasets, synthetic or automated trajectory generation, supervised classification, unsupervised anomaly detection, temporal deep learning, and an agentic AI layer for evidence-based anomaly investigation.
Do not claim to detect productivity or infer whether an employee is working. Restrict the problem to detecting simulated, automated, or statistically anomalous digital interaction.
Identify concrete research gaps supported by literature evidence.

## Run status
Gemini client configured; it is reserved for future source-grounded assistance.
## Evidence boundary
All paper and dataset records in this run retain a source URL or DOI when the source supplied one. Missing metadata is reported as `not reported`. The methodology is a proposed protocol, not a result or performance claim.

# Literature Summary

Retrieved 95 raw records, reduced to 80 deduplicated records, and retained 21 papers directly relevant to artificial or automated behavioural computer interaction.

- **P001 — Detecting of Robotic Imitation of Human on-the-Website Activity With Advanced Vector Analysis and Fractional Derivatives** (2024; OpenAlex). Relevance score: 62. Matched terms: bot detection, bot, automated, robotic imitation, robotic, mouse movement, mouse movements, mouse dynamics. Source: https://doi.org/10.1109/access.2024.3391377 | DOI: https://doi.org/10.1109/access.2024.3391377
- **P002 — Adaptive Behavioral Authentication for Bot Detection Using ML** (2025; OpenAlex). Relevance score: 46. Matched terms: bot detection, bot, non-human, mouse movement, cursor trajectories, keystroke, classification, machine learning. Source: https://doi.org/10.47392/irjash.2025.057 | DOI: https://doi.org/10.47392/irjash.2025.057
- **P003 — Detection of Advanced Web Bots by Combining Web Logs with Mouse Behavioural Biometrics** (2021; OpenAlex). Relevance score: 44. Matched terms: bot detection, bot, automated, mouse movement, mouse movements, mouse behaviour, behavioural biometrics. Source: https://doi.org/10.1145/3447815 | DOI: https://doi.org/10.1145/3447815
- **P004 — Clustering Web Users by Mouse Movement to Detect Bots and Botnet Attacks** (2021; OpenAlex). Relevance score: 44. Matched terms: bot detection, detect bots, bot, mouse movement, keyboard, machine learning, behavioral biometrics, clustering. Source: http://dx.doi.org/10.15368/theses.2021.10 | DOI: https://doi.org/10.15368/theses.2021.10
- **P005 — Datasets for bot detection using mouse behavior** (2024; OpenAlex). Relevance score: 38. Matched terms: bot detection, detect bots, bot, mouse behavior, cursor movement. Source: https://doi.org/10.21293/1818-0442-2024-27-3-118-124 | DOI: https://doi.org/10.21293/1818-0442-2024-27-3-118-124
- **P006 — Optimization of Tracking Algorithm on Mouse Movement Monitoring Platform in Medical Testing** (2026; OpenAlex). Relevance score: 38. Matched terms: bot, automated, automation, mouse movement, mouse behavior. Source: https://doi.org/10.26877/asset.v8i3.2879 | DOI: https://doi.org/10.26877/asset.v8i3.2879
- **P007 — Bot Detection Using Mouse Movements** (2023; OpenAlex). Relevance score: 36. Matched terms: bot detection, bot, mouse movement, mouse movements, mouse dynamics, cursor movement. Source: http://dx.doi.org/10.1109/dynamics60586.2023.10349640 | DOI: https://doi.org/10.1109/dynamics60586.2023.10349640
- **P008 — BeCAPTCHA-Mouse: Synthetic mouse trajectories and improved bot detection** (2022; OpenAlex). Relevance score: 34. Matched terms: bot detection, bot, synthetic, mouse trajectories. Source: https://doi.org/10.1016/j.patcog.2022.108643 | DOI: https://doi.org/10.1016/j.patcog.2022.108643
- **P009 — An interpretable machine learning approach to multimodal stress detection in a simulated office environment** (2023; OpenAlex). Relevance score: 34. Matched terms: automated, simulated, mouse movement, keyboard, typing, machine learning. Source: https://doi.org/10.1016/j.jbi.2023.104299 | DOI: https://doi.org/10.1016/j.jbi.2023.104299
- **P010 — The Roles and Modes of Human Interactions with Automated Machine Learning Systems** (2022; OpenAlex). Relevance score: 30. Matched terms: bot, automated, human-computer interaction, computer interaction, machine learning. Source: http://arxiv.org/abs/2205.04139 | DOI: https://doi.org/10.48550/arxiv.2205.04139
- **P011 — Elderly Fall Detection Systems: A Literature Survey** (2020; OpenAlex). Relevance score: 28. Matched terms: bot, robotic, human-computer interaction, computer interaction. Source: https://doi.org/10.3389/frobt.2020.00071 | DOI: https://doi.org/10.3389/frobt.2020.00071
- **P012 — An efficient user verification system via mouse movements** (2011; OpenAlex). Relevance score: 26. Matched terms: bot, mouse movement, mouse movements, mouse dynamics, classification, behavioral biometrics. Source: https://doi.org/10.1145/2046707.2046725 | DOI: https://doi.org/10.1145/2046707.2046725
- **P013 — User Authentication Through Mouse Dynamics** (2012; OpenAlex). Relevance score: 20. Matched terms: bot, mouse dynamics, mouse behavior, one-class. Source: https://doi.org/10.1109/tifs.2012.2223677 | DOI: https://doi.org/10.1109/tifs.2012.2223677
- **P014 — Similarity between vowels influences response execution in word identification** (2008; OpenAlex). Relevance score: 20. Matched terms: bot, mouse movement, mouse movements, classification. Source: https://doi.org/10.21437/interspeech.2008-532 | DOI: https://doi.org/10.21437/interspeech.2008-532
- **P015 — Deep Learning-based Human Pose Estimation: A Survey** (2023; OpenAlex). Relevance score: 20. Matched terms: bot, human-computer interaction, computer interaction, deep learning. Source: https://doi.org/10.1145/3603618 | DOI: https://doi.org/10.1145/3603618
- **P016 — Human-computer interactions with farm animals—enhancing welfare through precision livestock farming and artificial intelligence** (2024; OpenAlex). Relevance score: 18. Matched terms: bot, human-computer interaction, computer interaction. Source: https://doi.org/10.3389/fvets.2024.1490851 | DOI: https://doi.org/10.3389/fvets.2024.1490851
- **P017 — Fusion of eye movement and mouse dynamics for reliable behavioral biometrics** (2016; OpenAlex). Relevance score: 16. Matched terms: bot, mouse dynamics, behavioral biometrics. Source: https://doi.org/10.1007/s10044-016-0568-5 | DOI: https://doi.org/10.1007/s10044-016-0568-5
- **P018 — Detection of mild cognitive impairment based on mouse movement data of trail making test** (2022; OpenAlex). Relevance score: 16. Matched terms: automated, mouse movement, machine learning. Source: https://doi.org/10.1016/j.imu.2022.101120 | DOI: https://doi.org/10.1016/j.imu.2022.101120
- **P019 — Biometric Authentication Using Mouse Gesture Dynamics** (2013; OpenAlex). Relevance score: 14. Matched terms: bot, mouse dynamics. Source: https://doi.org/10.1109/jsyst.2012.2221932 | DOI: https://doi.org/10.1109/jsyst.2012.2221932
- **P020 — Sensing What Surveys Miss: Understanding and Personalizing Proactive LLM Support by User Modeling** (2026; OpenAlex). Relevance score: 14. Matched terms: bot, mouse movement. Source: https://doi.org/10.1145/3772318.3791191 | DOI: https://doi.org/10.1145/3772318.3791191
- **P021 — A multimodal dataset for understanding the impact of mobile phones on remote online virtual education** (2025; OpenAlex). Relevance score: 14. Matched terms: bot, keystroke. Source: https://doi.org/10.1038/s41597-025-05681-7 | DOI: https://doi.org/10.1038/s41597-025-05681-7

# Dataset Summary

Dataset candidates were restricted to interaction datasets with direct relevance to the experimental task.

## D001 — Mouse Dynamics Challenge Dataset
- Source: Mouse Dynamics Challenge
- Task: Mouse dynamics and behavioral biometric analysis using recorded user interaction sessions.
- Relevance: HIGH: directly contains genuine human mouse interaction trajectories suitable as the human behavior class and for anomaly-model training.
- Limitation: Does not by itself establish a mouse-jiggler or automation class. Automated traces must come from a separately documented source or controlled synthetic generation protocol.


# Directly Established Prior Work

The provided papers establish the following findings and methodologies regarding behavioral biometrics, bot detection, and user modeling:

*   **Mathematical and Vector Analysis for Bot Detection:** Non-integer order dynamics and spatial trajectories analyzed via fractional derivatives and vector cross products can distinguish human mouse movements from automated entities/bots on websites (P001).
*   **Machine Learning and Behavioral Metrics:** Combining keystroke dynamics and cursor trajectory features in structured datasets enables machine learning models to classify human versus bot interactions on web interfaces (P002).
*   **Multi-Source / Hybrid Web Bot Detection:** Integrating mouse movement biometrics (capturing spatial and temporal characteristics) with web server logs improves detection performance against advanced, human-like web bots compared to using a single modality (P003).
*   **Unsupervised Clustering for Bot Identification:** Unsupervised learning techniques can cluster users based on behavioral biometrics (such as mouse and keyboard usage) to flag automated bots without requiring user-interactive proofs like CAPTCHA (P004).
*   **Dynamic Feature Sets and Benchmarks:** Derived feature sets containing up to 150 dynamic characteristics extracted from mouse cursor movement patterns are utilized alongside specialized datasets (e.g., BOT1, BOT2) to evaluate and train bot detection systems (P005, P007).
*   **User Verification and Authentication via Mouse Dynamics:** Fine-grained, point-by-point angle-based metrics coupled with Support Vector Machines (SVMs) provide platform-independent user verification (P012). Furthermore, combining holistic and procedural features using eigenspace transformations or gesture dynamics supports user authentication within fixed tasks or short interaction windows (P013, P019).
*   **Multimodal Workplace and Cognitive Sensing:** Mouse dynamics, when combined with keyboard dynamics or physiological metrics (such as heart rate variability or electrodermal activity), can predict perceived stress, valence, arousal, and user cognitive state in simulated office or survey environments (P009, P020).
*   **Multimodal Biometric Fusion:** Fusing mouse dynamics with eye-tracking data via Dynamic Time Warping (DTW) dissimilarity matrices improves accuracy in user authentication (P017).
*   **Health and Cognitive Monitoring:** Computer mouse movement patterns recorded during structured digital tasks (e.g., Trail Making Test) can classify individuals with mild cognitive impairment versus healthy controls (P018).
*   **Out-of-Domain Contexts:** The corpus includes studies on physical laboratory animal tracking in medical setups (P006), human pose estimation in computer vision (P015), farm animal-computer interaction (P016), speech identification dynamics (P014), and theoretical HCI frameworks in AutoML (P010). Abstract information for synthetic trajectory generation in BeCAPTCHA-Mouse is not reported in the provided text (P008).

# Closest Existing Work

The papers closest to the domain of Fauxductivity are those addressing the identification of automated or simulated mouse and interaction behavior:

1.  **P001 ("Detecting of Robotic Imitation of Human on-the-Website Activity With Advanced Vector Analysis and Fractional Derivatives"):** Most closely aligns with detecting simulated movement trajectories by focusing specifically on mathematical deviations from expected human trajectories using vector cross products and fractional derivatives.
2.  **P003 ("Detection of Advanced Web Bots by Combining Web Logs with Mouse Behavioural Biometrics"):** Directly addresses advanced bots that attempt to evade detection by mimicking human-like behavioral biometrics and browser fingerprints.
3.  **P002 & P004 ("Adaptive Behavioral Authentication for Bot Detection Using ML" / "Clustering Web Users by Mouse Movement to Detect Bots and Botnet Attacks"):** Address distinguishing human users from non-human/bot interactions using mouse dynamics, cursor trajectories, and unsupervised/supervised machine learning.
4.  **P005 & P007 ("Datasets for bot detection using mouse behavior" / "Bot Detection Using Mouse Movements"):** Focus on analyzing dynamic cursor features and evaluating datasets specifically created to detect automated bot behavior via mouse movement patterns.

# Candidate Research Gaps

*   **Detection of Desktop "Fauxductivity" vs. Web Bots:** Existing bot detection literature predominantly addresses web-based automated scripts, web scrapers, or malicious web bots (P001, P002, P003, P004). There is insufficient evidence in the provided papers regarding the detection of background artificial activity tools (e.g., hardware/software mouse jigglers, simulated idle-prevention scripts) designed specifically to emulate continuous presence in productivity software.
*   **Long-Term Task-Agnostic Productivity Contexts:** Current mouse dynamic authentication and bot detection methods rely either on short fixed-gesture tasks (P013, P019), specific web navigation sessions (P001, P003), or structured diagnostic tests (P018). There is insufficient evidence on how mouse dynamics classifiers perform over long-duration, unstructured workspace activity where genuine human micro-pauses or subtle idle movements occur.
*   **Multimodal Integration for Simulated Presence:** While multimodal models combining mouse dynamics with keyboard biometrics, physiological sensors, or web logs exist for stress detection and bot identification (P002, P003, P009, P020), there is insufficient evidence in the provided dataset regarding how mouse dynamics combine with clickstream, scrolling, or keyboard dynamics to detect artificial presence generation specifically.
*   **Missing Data on Synthetic Trajectories:** Because the abstract for P008 ("BeCAPTCHA-Mouse") is not reported, evidence regarding state-of-the-art synthetic mouse trajectory generation and its specific impact on benchmark detection models remains missing within this corpus.

# Proposed Contribution Boundary

To advance the project without asserting novelty or claiming to be the first:

*   **Domain Focus:** Focus on detecting artificial presence artifacts (e.g., software cursor loops, jitter scripts, simulated active states) rather than standard malicious web-scraping bots.
*   **Feature Extraction Scope:** Apply spatial, temporal, and vector-based metrics—such as point-by-point angle changes (P012), fractional derivatives, and trajectory cross products (P001)—specifically to separate organic human micro-movements from scripted or hardware-assisted artificial cursor movements.
*   **Modular Behavioral Pipeline:** Build an extensible framework centered initially on mouse dynamics, structured to allow future integration of additional streams (keyboard dynamics, clickstream, scrolling) as defined in broader behavioral frameworks (P002, P009).

# Experimental Implications

Based on the retrieved evidence, immediate experiments should be structured as follows:

1.  **Data Collection and Synthesis:**
    *   Assemble a baseline dataset of organic human mouse interactions collected during routine computer use (drawing upon feature extraction protocols from P005, P007, P013).
    *   Generate a complementary dataset of artificial interaction traces under controlled conditions, incorporating:
        *   Deterministic software scripts (e.g., linear cursor paths, fixed geometric patterns).
        *   Randomized/noise-injected movement scripts.
        *   Hardware-based mouse jigglers/movers.
2.  **Feature Baseline Implementation:**
    *   Extract spatial and dynamic features established in prior work, including 150+ dynamic movement metrics (P005), point-by-point angle metrics (P012), procedural/holistic task features (P013), and vector/fractional derivative trajectory characteristics (P001).
3.  **Model Evaluation:**
    *   Train and evaluate supervised classifiers (e.g., SVMs, Random Forests, Gradient Boosting as used in P002, P009, P012) and unsupervised clustering techniques (P004) on binary classification tasks (Organic Human vs. Artificial/Simulated Activity).
    *   Measure classification performance using standard metrics (Accuracy, F1-Score, Equal Error Rate, False Acceptance/Rejection Rates) across varying time-window lengths (e.g., short 10–20 second windows versus multi-minute windows).
4.  **Feature Importance & Explainability:**
    *   Apply feature attribution analysis (such as SHAP values, as demonstrated in P009) to determine which specific spatial-temporal metrics (e.g., velocity changes, trajectory curvature, angular variation) contribute most strongly to identifying artificial activity patterns.

# Hostile Peer-Review Report

- **Citation audit:** 21 paper records were retrieved. Do not cite a record in prose unless its preserved URL or DOI is present. Records lacking a usable source URL: none.
- **Novelty objection:** keyword-level evidence and abstracts cannot establish novelty. Reject any claim that this is the first system until a documented systematic review and full-text comparison are completed.
- **Dataset mismatch:** a dataset of human mouse trajectories does not, by itself, contain a `mouse jiggler` or simulated-activity label. Do not relabel natural traces as automation without a documented generation protocol.
- **Label audit:** 0 retrieved dataset record(s) have labels not reported in catalogue metadata. Corrections: inspect each landing page, retain a source URL, and exclude unverified labels from supervised claims.
- **Leakage risk:** random event-level splits can place the same participant/session in train and test. Use participant- and, where possible, session-independent splits; fit scaling/feature selection only on training data.
- **Confounding variables:** device DPI, polling rate, operating system, screen resolution, task, accessibility tooling, and network/browser context can dominate trajectory features. record or stratify them; do not interpret them as intent.
- **Invalid productivity assumption:** detecting periodic motion cannot prove lack of productive work. Frame the target as trace-level automation/simulation detection, not employee productivity or misconduct inference.
- **Reproducibility correction:** publish search date, exact queries, record identifiers, preprocessing code, split seeds, model settings, and exclusions. Preserve raw source links.
- **Evaluation objection:** report per-class precision/recall, false-positive rates, calibration, uncertainty intervals, and participant-level variability—not accuracy alone.
- **Ethics/privacy:** mouse trajectories can be behavioural biometric data. minimize collection, obtain consent/IRB-equivalent approval as applicable, de-identify, control access, and assess misuse in workplace surveillance.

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
