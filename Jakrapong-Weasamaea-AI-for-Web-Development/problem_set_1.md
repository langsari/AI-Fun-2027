# Problem Set 1: 16-Week Self-Learning & Hands-On AI/ML Syllabus (IPO Framework)

- **Student Name:** Jakrapong Weasamaea
- **Student ID:** 671431002
- **Course:** Artificial Intelligence Fundamentals (AI-Fun-2027)
- **Focus Track:** AI for Web Development & Practical Applications

## Overview & Learning Approach
This 16-week progressive syllabus is designed for self-paced learning and hands-on practice in Artificial Intelligence (AI) and Machine Learning (ML). Every module follows the **Input → Process → Output (IPO)** engineering lifecycle loop so that learners build concrete artifacts, test ideas with real data, and connect AI/ML workflows to practical software and web applications.

---

## 16-Week Progressive Syllabus (Input → Process → Output)

### Phase 1: Foundations, Data & Environment Setup (Weeks 1–4)

#### Week 1: AI vs. ML Fundamentals & Problem Framing
- **Input:** Problem statements, real-world use cases (e.g., web recommendation, booking demand, user support), and basic Python knowledge.
- **Process:** Distinguish AI, ML, and rule-based programming; identify suitable ML problem types (classification, regression, clustering) and define success metrics.
- **Output:** A written problem-framing brief mapping a real-world scenario to an ML objective and evaluation metric.

#### Week 2: Reproducible Environments & Data Handling Tools
- **Input:** Raw CSV/JSON datasets and Conda/Python environment setup instructions.
- **Process:** Set up isolated environments (`conda`), work in JupyterLab/VS Code, and explore data using `pandas` and `numpy`.
- **Output:** An exported `environment.yml` file and a clean exploratory data notebook showing data types, missing values, and summary statistics.

#### Week 3: Data Cleaning, Preprocessing & Feature Engineering
- **Input:** Messy raw datasets containing missing values, outliers, categorical text, and unscaled numeric features.
- **Process:** Handle missing data, encode categorical variables, normalize/scale features, and split data into train/validation/test sets without data leakage.
- **Output:** A reusable preprocessing pipeline script/notebook and a cleaned dataset ready for modeling.

#### Week 4: Exploratory Data Analysis (EDA) & Visual Workflows
- **Input:** Cleaned tabular dataset and analytical questions.
- **Process:** Generate distributions, correlations, and trend charts using `matplotlib`/visual tools (and compare visual node workflows such as KNIME with code).
- **Output:** An EDA summary report with key visual insights and hypotheses for feature selection.

---

### Phase 2: Core Supervised & Unsupervised Machine Learning (Weeks 5–9)

#### Week 5: Linear & Logistic Regression (Baseline Models)
- **Input:** Preprocessed feature matrix `X` and target vector `y` (continuous for regression, binary/multi-class for classification).
- **Process:** Train baseline linear/logistic regression models using `scikit-learn`, inspect weights/coefficients, and make predictions.
- **Output:** A baseline model notebook with benchmark accuracy/RMSE scores serving as a reference point.

#### Week 6: Decision Trees, Random Forests & Ensemble Methods
- **Input:** Feature set `X`, target `y`, and baseline evaluation results.
- **Process:** Train tree-based and ensemble models, inspect feature importance, and compare overfitting vs. generalization.
- **Output:** A model comparison table and feature-importance chart identifying top predictors.

#### Week 7: Model Evaluation, Validation & Hyperparameter Tuning
- **Input:** Candidate ML models, training/validation splits, and error analysis findings.
- **Process:** Apply cross-validation, confusion matrices, precision/recall/F1 or MAE/RMSE, and grid/random search tuning.
- **Output:** A tuned model configuration and an error analysis note documenting common failure cases.

#### Week 8: Unsupervised Learning — Clustering & Dimensionality Reduction
- **Input:** Unlabeled feature data (e.g., user behavior or item attributes).
- **Process:** Apply clustering (such as K-Means) and dimensionality reduction (such as PCA) to group similar items or visualize high-dimensional data.
- **Output:** Cluster profiles/segments and visual scatter plots interpreting each group.

#### Week 9: Mid-Term Mini-Project — End-to-End Tabular ML Pipeline
- **Input:** A complete domain dataset from start to finish.
- **Process:** Execute the full IPO cycle—data cleaning, feature engineering, model training, tuning, and validation—inside a structured workflow.
- **Output:** A documented end-to-end ML notebook/report with reproducible results and lessons learned.

---

### Phase 3: Applied AI, Text/Vision Basics & Integration (Weeks 10–13)

#### Week 10: Working with Text & Structured/Semi-Structured Data
- **Input:** Text records, logs, or metadata alongside structured attributes.
- **Process:** Clean text, build vector representations (e.g., TF-IDF / embeddings), and train simple classification or retrieval/similarity models.
- **Output:** A text/hybrid prototype with sample test queries and evaluation results.

#### Week 11: Introduction to Neural Networks & Deep Learning Concepts
- **Input:** Tabular or image/sequence data and basic neural network architecture concepts (layers, activations, loss, backpropagation).
- **Process:** Build a small neural network, observe training vs. validation loss curves, and test regularization/dropout to prevent overfitting.
- **Output:** A training log/plot and short reflection on when neural networks help vs. when simpler ML models are better.

#### Week 12: Connecting ML Models to APIs & Web Interfaces
- **Input:** A trained ML model artifact (e.g., saved model file) and input schema validation rules.
- **Process:** Wrap model inference in a backend service/API endpoint, test request/response payloads, and handle invalid inputs or edge cases gracefully.
- **Output:** A working inference script/API prototype returning structured JSON predictions for sample web inputs.

#### Week 13: Monitoring, Latency, Edge Cases & Reliability
- **Input:** Live/simulated requests, inference latency measurements, and out-of-distribution (OOD) test inputs.
- **Process:** Measure response time, test edge cases (empty fields, extreme values, unseen categories), and design fallback behavior.
- **Output:** A reliability & edge-case checklist with concrete fixes for failure scenarios.

---

### Phase 4: Capstone Project, Documentation & Review (Weeks 14–16)

#### Week 14: Capstone Architecture & Data Pipeline Build
- **Input:** Chosen capstone problem statement, data sources, and IPO design plan.
- **Process:** Build the data ingestion, preprocessing, and model training pipeline for the capstone project.
- **Output:** Version-controlled code and intermediate data/model outputs in the project repository.

#### Week 15: Capstone Refinement, Testing & Web/App Integration
- **Input:** Initial capstone model and user/application workflow requirements.
- **Process:** Refine model performance, integrate predictions into a clean front-end/demo flow, and run end-to-end tests.
- **Output:** A functional prototype demo and test results showing real inputs producing clear outputs.

#### Week 16: Final Documentation, Reflection & Presentation
- **Input:** Complete capstone codebase, metrics, limitations, and IPO summary.
- **Process:** Write clear `README`/documentation, explain design trade-offs and limitations honestly, and prepare a concise walkthrough.
- **Output:** Final documented repository submission and self-assessment summary.
