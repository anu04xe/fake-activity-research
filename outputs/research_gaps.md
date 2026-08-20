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
