# Problem Set 2: AI/ML vs. Traditional Programming, Capabilities & Human-in-the-Loop

- **Student Name:** Jakrapong Weasamaea
- **Student ID:** 671431002
- **Course:** Artificial Intelligence Fundamentals (AI-Fun-2027)
- **Focus Track:** AI for Web Development & Practical Applications

---

## 1. AI & Machine Learning vs. Traditional Programming

### Key Conceptual Differences
* **Traditional Programming (Rule-Based Logic):** A software engineer explicitly writes deterministic rules (`if/else`, SQL queries, validation logic, business workflows) and feeds input data into the program to produce outputs. Behavior is predictable and auditable, as every rule is manually authored.
* **Machine Learning (Data-Driven Patterns):** Instead of hard-coding every rule, engineers provide historical input data along with target labels/outcomes (or structure for unsupervised learning) and train an algorithm to learn statistical patterns or decision boundaries that map inputs to outputs.
* **Artificial Intelligence (Broader Capability):** Encompasses ML as well as broader systems capable of perception, reasoning, language understanding, planning, or decision support—often combining ML models with traditional code, APIs, and business rules.

### Comparison Table

| Dimension | Traditional Programming | Machine Learning |
| :--- | :--- | :--- |
| **Core Logic** | Explicitly coded rules and algorithms | Learned statistical patterns from data |
| **Inputs to Build** | Rules + Data | Training Data + Target/Objective + Model Family |
| **Predictability & Debugging** | Deterministic; easy to trace line by line | Probabilistic; requires evaluation metrics, error & data analysis |
| **Handling Edge Cases / Nuance** | Struggles when rules grow too complex or ambiguous | Adapts better to noisy/high-dimensional data if represented in training data |
| **Maintenance** | Requires updating code/rules when policies change | Requires monitoring data drift, retraining, and re-evaluating models |

### Concrete Examples (Web & Application Context)
1. **Access Control & Booking Validation (Traditional Programming):** Checking whether a logged-in user has permission to reserve a lab workstation at a specific time slot using database queries and deterministic conditions (`start_time < end_time`, no overlapping active reservation). Exact rules are mandatory here.
2. **No-Show / Demand Risk Scoring or Support Ticket Triage (Machine Learning):** Estimating the probability that a user request is urgent or needs specialized routing based on historical ticket text, category, and resolution patterns—where rigid keyword rules break down easily.

---

## 2. Strengths, Limitations & Task Division Between AI/ML and Traditional Code

### Where AI/ML Excels
* Recognizing patterns in unstructured or messy data (text, images, audio, logs, user behavior).
* Making probabilistic predictions or rankings when exact deterministic rules are hard to write.
* Scaling repetitive classification, scoring, or similarity matching across large datasets.

### Key Limitations & Failure Modes
* **Data Dependence & Bias:** Models inherit biases, gaps, and errors present in training data.
* **Data & Concept Drift:** Real-world user behavior or data distributions shift over time, degrading accuracy without retraining.
* **Lack of True Causal or Common-Sense Grounding:** Statistical correlation does not guarantee causal understanding or safety in novel situations.
* **Hallucination / Confidence Miscalibration:** Models can produce plausible-sounding but wrong outputs or overconfident predictions on unfamiliar inputs.
* **Compute, Latency & Maintenance Overhead:** Training, versioning, monitoring, and serving models add system complexity compared to simple functions.

### Dividing Tasks Between AI/ML and Traditional Programming
In real software systems, **AI/ML should not replace deterministic software engineering**; instead, they work best together:
* **Use Traditional Programming for:** Authentication, authorization, financial/database transactions, schema validation, audit logging, and strict compliance rules where correctness must be exact and verifiable.
* **Use AI/ML for:** Ranking/recommendations, noisy text/image classification, anomaly/risk scoring, or drafting/summarizing content—always wrapped behind validation, guardrails, and business rules.

---

## 3. Unique Human Capabilities & Human-in-the-Loop (HITL) Design

### What Humans Do Uniquely Well
* **Value Judgment, Ethics & Accountability:** Deciding what *should* be done, weighing ethical trade-offs, and taking legal/moral responsibility for outcomes.
* **Contextual & Cultural Nuance:** Interpreting unspoken intent, local context, ambiguity, and shifting social norms beyond historical data.
* **Problem Framing & Creative Synthesis:** Asking the right questions, inventing new product ideas, and connecting insights across unrelated domains.
* **Empathy & Interpersonal Trust:** Communicating with care, resolving conflicts, and building trust with users or stakeholders.

### Designing Effective Human-in-the-Loop (HITL) Systems
A strong HITL workflow places humans where judgment and accountability matter most while letting automation handle routine volume:
1. **Confidence & Risk Routing:** Auto-handle low-risk, high-confidence cases; route low-confidence, ambiguous, or high-stakes cases (e.g., account suspension, medical/financial/legal impact, safety flags) to a human reviewer.
2. **Clear Explanations & Evidence:** Show reviewers *why* the model flagged an item (key features, retrieved context, confidence score, and history) rather than a bare label.
3. **Frictionless Override & Feedback Loop:** Let humans approve, edit, or override decisions easily, and log corrections (with privacy/quality controls) to improve future evaluation and retraining.
4. **Clear Authority & Fallback:** Define who has final sign-off authority and ensure a safe fallback exists if the model is unavailable or uncertain.
