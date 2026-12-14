# Problem Set 2: Foundations, Capabilities, and Limits of AI and ML

**Course:** Artificial Intelligence Fundamentals
**Author:** Sidiki Camara
**Date:** 14 December 2026

## Contents

- [Problem 1: What is AI/ML, and why do we need it?](#problem-1-what-is-aiml-and-why-do-we-need-it)
- [Problem 2: Capabilities, strengths and limitations](#problem-2-capabilities-strengths-and-limitations)
- [Problem 3: Uniquely human capabilities in an AI world](#problem-3-uniquely-human-capabilities-in-an-ai-world)

---

## Problem 1: What is AI/ML, and why do we need it?

### 1.1 Definitions and relationship

**Artificial Intelligence (AI)** is the field of building systems that perform tasks normally requiring human intelligence, such as reasoning, planning, perceiving or using language. A chess program that searches possible moves is AI, even if it learns nothing.

**Machine Learning (ML)** is a branch of AI in which a system learns patterns from data instead of following hand-written rules. A spam filter trained on labelled emails is an example.

All ML is AI, but not all AI is ML. A route planner using a search algorithm on a fixed map is AI without ML. A model that predicts travel time from past traffic is ML.

### 1.2 ML versus traditional programming

| Aspect | Traditional programming | Machine learning |
| --- | --- | --- |
| Input | Data and hand-written rules | Data and, often, the expected answers |
| Process | The computer applies the rules | An algorithm adjusts a model to reduce its errors |
| Output | Answers | A trained model, then used to produce predictions |
| Spam example | Block emails containing "free money" | Learn from thousands of emails marked spam or not spam |
| Adapting to change | A programmer edits the rules | The model is retrained on new data |

### 1.3 Why use ML?

**Handwritten digit recognition on bank cheques.** People write the same digit in countless shapes, slants and thicknesses. No practical list of pixel rules covers them all. A model trained on many labelled digits learns the variations and generalizes to new handwriting.

**Credit card fraud detection.** Fraud depends on combinations of amount, place, time, device and spending habits, and fraudsters change tactics. Fixed rules such as "block purchases abroad" miss new fraud and annoy honest travellers. ML scores each transaction against learned behaviour and can be retrained as tactics change.

---

## Problem 2: Capabilities, strengths and limitations

### 2.1 Where AI/ML excels

On narrow, well-defined tasks with plenty of representative data, AI/ML can match or beat people in speed, scale and consistency.

| Task | Real example | Why ML suits it |
| --- | --- | --- |
| High-dimensional pattern recognition | AlphaFold predicting the 3D shape of proteins | Models capture interactions among very many variables; large sets of known structures exist |
| Large-scale forecasting | Predicting demand for thousands of supermarket products every day | The same method runs on every product, using long sales histories, prices and holidays |
| Fast, repetitive decisions | Screening card payments for fraud in milliseconds | Clear input, frequent feedback and no fatigue |

### 2.2 Where AI/ML fails

| Task | Real example | Why models struggle |
| --- | --- | --- |
| Causal reasoning | Sales of ice cream and drownings rise together | Models trained on correlations do not learn that hot weather causes both |
| Rare cases with little data | A self-driving car meeting an unusual object on the road | There are too few similar training examples, and the model may be confidently wrong |
| Shifting real-world contexts | Demand forecasts breaking down when COVID-19 lockdowns began | The new data no longer resembled the training data (distribution shift) |

### 2.3 Task decomposition: loan approval

| Step | Who does it | Reason |
| --- | --- | --- |
| 1. Collect the application and documents | Software with fixed rules | The required fields are known in advance |
| 2. Read payslips and bank statements | ML, with human check of unclear cases | Layouts vary; errors are possible |
| 3. Check legal eligibility | Fixed rules | Legal criteria must be applied exactly and be auditable |
| 4. Detect suspected fraud | ML flags, human investigates | A flag is not proof |
| 5. Estimate default risk | ML | Many variables and historical repayment data |
| 6. Decide borderline or refused cases | Loan officer | Personal context and fairness matter |
| 7. Explain the decision and handle appeals | Loan officer | The applicant needs reasons and an accountable person |
| 8. Monitor bias and accuracy | Risk team | Past data can carry discrimination, and conditions change |

---

## Problem 3: Uniquely human capabilities in an AI world

### 3.1 The human edge

**Moral accountability.** When a judge sentences someone, a person must answer for that choice. A model can estimate a risk score, but it cannot accept responsibility, feel obligation or be meaningfully punished. A statistical pattern is not a duty.

**Lived empathy.** A nurse comforting a family after a death draws on her own experience of loss and on a real relationship. A chatbot can produce kind words learned from text, but nothing shows that it feels or shares that experience.

**Navigating value trade-offs.** A school head deciding whether to expel a student must weigh safety, fairness and the child's future. Past data describes what people did, not what should be done. Choosing which value comes first is a judgment that people must own and defend.

### 3.2 Human-in-the-loop system for teaching

| Task | AI/ML responsibility | Teacher responsibility |
| --- | --- | --- |
| Exercises | Draft exercises at several levels | Choose and correct them |
| Marking | Grade multiple-choice and code tests; draft feedback | Grade essays and projects, review appeals, confirm final marks |
| Progress | Flag students whose results drop | Talk with the student and find the cause |
| Lesson planning | Suggest topics the class has not mastered | Set goals and adapt the lesson in class |
| Discipline and wellbeing | No decision | Decide, and involve families or specialists |

**The loop:** students submit work, AI analyses it and proposes feedback, the teacher reviews and decides, and the teacher's corrections are used to check and improve the system.

**Justification:** AI takes the repetitive, high-volume work where errors can be checked. The teacher keeps the decisions that affect a student's future, because they need context, empathy and an accountable person. Students can always ask the teacher to review an AI result.
