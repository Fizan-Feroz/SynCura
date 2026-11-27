# SynCura Presentation Script (11-Slide Interactive HTML Deck)

**Deck:** `ppt/SynCura_Presentation.html` (11 slides, ~7–8 minutes)
**Team:** Abdul Ahad Ikkeri (`4PA24CS002`), Fathima Reeha (`4PA24CS026`), Fizan Feroz (`4PA24CS032`) | **Guide:** Divya K

---

## Slide 1: Title & Live Monitor Strip (~25s)
Good morning/afternoon everyone. We are presenting **SynCura** — a Predictive ICU Monitoring System built as an explainable research prototype.

At the bottom, you can see our live bedside-monitor metaphor: continuous vitals feeding into a real-time 0–100 risk score. Our team is Abdul Ahad Ikkeri, Fathima Reeha, and Fizan Feroz, guided by Divya K.

---

## Slide 2: Clinical Problem (~40s)
ICU mortality ranges between 10% and 29%, and deterioration is a process rather than a single event.

Current bedside scores like **NEWS2** and **SOFA** rely on manual, single-timepoint thresholds. They miss how fast vitals are drifting and how signals interact.

As the 90-minute trajectory on the right shows, Heart Rate climbs and SpO2 drops gradually — SynCura catches that combined trend **38 minutes earlier** than a static threshold firing.

---

## Slide 3: Literature Survey & The Gap (~45s)
Our base paper is **Zheng et al. (2025)** in *JMIR* — a time-aware bidirectional attention LSTM on 176,344 MIMIC-IV stays reaching 0.936 dynamic AUROC. However, it is retrospective till discharge (inflating to 0.989 with hindsight) and drops to 0.81 / 0.76 cross-hospital.

Supporting studies back our design choices: **Yan et al. (2026)** showed plain LSTMs (0.802) beat Transformers (0.764) on irregular vitals; **Choi et al. (2020)** proved attention models beat NEWS2; **Li et al. (2025)** quantified a +0.073 AUC gain from attention alone; and **Sadanandan (2026)** established 0.70–0.85 as the expected band for vitals-only systems.

The gap is simple: *papers stop at AUC — we ship the full explainable path.*

---

## Slide 4: The 12 Clinical Signals (~35s)
We track 12 core clinical signals: **six fast vitals** that catch the crash — Heart Rate, Respiratory Rate, Temperature, Systolic BP, Diastolic BP, and SpO2 — and **six slow labs and neuro markers** that explain the cause — GCS, BUN, Creatinine, WBC, Platelets, and Glucose.

We tested a 20-feature variant and it scored worse, so the canonical 12-feature set stands, and we expand it into 116 engineered features for our LightGBM branch.

---

## Slide 5: Multi-Corpus Dataset Scale (~35s)
Our data spans **58,723 ICU stays** and over **1.2 million 90-minute windows** across three sources:
- **PhysioNet 2019** (40,335 stays) for multi-center foundation pretraining
- **PhysioNet 2012** (12,000 stays) for fine-tuning, calibration, and our unseen 706-patient Set-B holdout
- **VitalDB** (6,388 patients) for external surgical cross-validation

Crucially, `ml/dataset.py` uses strictly causal per-window interpolation and train-only normalization (`ml/scaler.json`) with `GroupShuffleSplit` — **0% patient-level leakage**.

---

## Slide 6: Model Architecture (~45s)
Our **Level 3 Multi-Scale Hybrid Ensemble** fuses two complementary branches:
1. A **2-layer Attention-LSTM** (hidden size 96) with Bahdanau temporal attention over the 90-minute window, plus a Context MLP for 24-hour trends.
2. A **LightGBM GBDT** trained on 116 engineered clinical features (volatility, shock indices, summary stats).

These are combined via meta-stacking into a 0–100 risk score. In our live FastAPI backend, we serve the lightweight **v2 Attention-LSTM Ensemble** (`e12 + e13 + c53`) for fast millisecond CPU inference.

---

## Slide 7: Dual Explainability — WHEN, WHAT, NEXT (~45s)
A score alone isn't enough at the bedside, so SynCura gives clinicians three things:
1. **WHEN** — Temporal attention weights highlight the exact minutes in the 90-minute window where the patient started destabilizing.
2. **WHAT** — TreeSHAP bars show which features pushed risk up (like dropping SpO2 or rising RespRate) or pulled it down.
3. **NEXT** — Recommended bedside protocols, such as verifying airway/O2, ordering a stat ABG, or drawing blood cultures.

---

## Slide 8: Experimental Results (~40s)
On the unseen 706-patient PhysioNet 2012 Set-B holdout (16,944 windows, 0% leakage), our Level 3 Hybrid Ensemble achieves **0.8473 AUROC** — sitting at the very top of the 0.70–0.85 vitals-only literature band.

At threshold 0.80 it reaches **86.65% peak accuracy** (95.96% specificity), and at Youden's J (0.50) it catches **78.25% of deteriorating patients**. We also report our deployed v2 Attention-LSTM baseline honestly: **0.840** validation and **0.834** fresh Set-B holdout (locked slices: 0.828 A, 0.818 B).

---

## Slide 9: Interactive Operating Curve (~45s)
*(Use the threshold presets / slider live here.)*

If asked why accuracy at 0.50 is 76.58%: in ICU data, only ~14% of stays end in mortality. A dummy model predicting "all survive" gets 85.8% accuracy with **0% sensitivity** — missing every dying patient.

That's why we provide a tunable operating curve: clinicians can slide between **Early Sepsis Mode (0.40, 85.5% recall)**, **Balanced Safety (0.50, 78.25% recall)**, and **Peak Accuracy (0.80, 86.65% accuracy, 95.96% specificity)**.

---

## Slide 10: Paper Claims vs. Clinical Reality (~30s)
We state our limitations openly: unlike retrospective studies that hit 0.989 AUROC at discharge via hindsight, SynCura enforces a strict 90-minute causal window, reports false alarms and precision across the full operating curve, and queues confirmed misses for **offline** weighted retraining — never unsafe live weight patching. It is a **research prototype**, not a cleared medical device.

---

## Slide 11: Full Stack & Future Roadmap (~30s)
Everything runs end-to-end: `Vitals / ESP32` → `FastAPI /ingest` → `SQLite` → `Scorer + TreeSHAP` → `React 18 Bedside Monitor UI` + `Discord & Telegram alert bots`, aligned with **UN SDG 3** (Good Health) and **SDG 9** (Explainable AI Infrastructure).

Future work covers prospective clinical pilot & decision-curve calibration, RealMIP generative imputation, BioBERT clinical notes fusion, and Edge TinyML on ESP32 gateways. Thank you — we welcome your questions.

---

## Quick Q&A Cheat Sheet
- **What's running live vs. offline?** Live backend (`backend/inference.py`) serves the 3-model `v2` Attention-LSTM ensemble (`e12 + e13 + c53`, ~0.834–0.840 AUC) for fast CPU inference; the Level 3 Hybrid (`Attention-LSTM + LightGBM`, 0.8473 AUROC) is our offline/research upgrade in `ml/models_level3.py`.
- **Why LSTM instead of Transformer?** Yan et al. (2026) showed plain LSTM (0.802) beats Transformers (0.764) on sparse, irregularly sampled ICU vitals, with much lower inference cost.
- **Is it hospital-ready?** No — research prototype; requires prospective trials, IRB approval, calibration, and SaMD regulatory clearance.
