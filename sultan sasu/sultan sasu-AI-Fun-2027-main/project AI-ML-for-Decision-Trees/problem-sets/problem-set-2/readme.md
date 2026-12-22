Problem Set 2: Foundations, Capabilities, and Limits of AI & Machine Learning:

Student Name: Sultan Sasu
Student ID: 681431004
Course: Artificial Intelligence Fundamentals
Date: 9/12/2026


PROBLEM 1: WHAT IS AI/ML, AND WHY DO WE NEED IT?

1.1 Define and Distinguish
Artificial Intelligence (AI) is the broad field of building systems that perform tasks that normally need human intelligence, such as understanding language, recognizing images, planning, and making decisions. Machine Learning (ML) is a subset of AI in which a system learns patterns from data instead of being given fixed rules. The relationship is that all ML is AI, but not all AI is ML. For example, a chess program that follows hand-written rules is AI but not ML. A spam filter that learns from thousands of labeled emails is ML, and therefore also AI. Deep learning is in turn a subset of ML that uses large neural networks.

1.2 ML vs. Traditional Programming
In traditional programming, a human writes the rules. The inputs are data plus rules, the processing follows those rules exactly, and the output is the answer. For example, "if the temperature is above 30, turn on the fan".
In machine learning, the inputs are data plus the correct answers (labels). The processing is a training algorithm that searches for the rules that link them, and the output is a trained model. That model can then be applied to new data to make predictions. For example, instead of writing rules to detect spam, we give the algorithm many emails labeled "spam" or "not spam" and it works out the patterns itself.

1.3 Why Use ML? Two examples
(a) Image recognition (for example, detecting skin cancer from photos). A programmer cannot write explicit rules for every shape, color, lighting condition and skin type. The rules would be endless and would still miss cases. An ML model trained on thousands of labeled images learns the patterns itself and can reach doctor-level accuracy.

(b) Spam and fraud detection. Spammers and fraudsters constantly change their tricks. A fixed rule list becomes outdated and has to be rewritten by hand all the time. An ML model can be retrained on new data and adapt to new patterns, and it can combine thousands of weak signals that no human could list.

In both cases the problem is too complex, too variable, or too fast-changing for hand-written rules, which is where ML is the better solution.


PROBLEM 2: CAPABILITIES, STRENGTHS, AND LIMITATIONS OF AI/ML

2.1 Where AI/ML Excels
(1) High-dimensional pattern recognition. Examples: detecting tumors in medical scans, or face recognition. Models can process millions of pixels and find subtle patterns that humans miss. Neural networks are built to handle high-dimensional data and learn useful features automatically.

(2) Large-scale forecasting and optimization. Examples: predicting electricity demand, delivery route planning, or product recommendations on Netflix and Amazon. Computers can process huge datasets and combine thousands of variables at once, and they do not get tired.

(3) Speed and consistency on repetitive data tasks. Examples: scanning millions of transactions for credit card fraud, or translating text. Models work 24/7 at great speed, apply the same standard every time, and improve as they receive more data.
The technical traits behind all three are: the ability to learn from large datasets, fast parallel computation, and no fatigue or mood changes.

2.2 Where AI/ML Fails
(1) Causal reasoning. A model may learn that ice cream sales and drowning both rise in summer, but it cannot tell that the heat causes both. Current models find correlations in data, not cause-and-effect, unless they are specially designed to do so.

(2) Rare edge cases and sparse data. Example: a self-driving car meeting an unusual situation such as a person in a costume crossing the road. If something was not in the training data, the model may fail without warning, because ML generalizes from past examples.

(3) Shifting real-world contexts (distribution shift). Example: a model trained to predict customer behavior before COVID-19 performed badly when behavior suddenly changed. Models assume that the future looks like the past, so when the world changes their accuracy drops until they are retrained.
Other known weaknesses include hallucination in language models, which can state false facts confidently, and bias inherited from training data.

2.3 Task Decomposition: Medical Diagnosis (example: diagnosing lung disease)
Step 1. Collect patient history and symptoms: Human, because it needs trust, empathy and the ability to ask follow-up questions.
Step 2. Analyze X-ray or CT images: AI, because pattern recognition on images is a strength of ML. It can flag suspicious areas quickly.
Step 3. Combine results with lab tests and risk factors: AI and human together. AI can calculate risk scores while the doctor reviews them in context.
Step 4. Make the final diagnosis: Human (doctor), because it requires judgment, accountability, and handling unusual cases.
Step 5. Choose and discuss treatment: Human, because it involves the patient's values, fears and circumstances, and needs informed consent.
Step 6. Monitor patients over time: AI and human together. AI tracks data from wearables and records, and alerts the doctor when something changes.
Summary: AI handles data-heavy, repetitive pattern tasks, while humans handle judgment, communication and responsibility.


PROBLEM 3: UNIQUELY HUMAN CAPABILITIES IN AN AI WORLD

3.1 The Human Edge
(1) Moral accountability. When a decision harms someone, a person or institution must take responsibility. A model cannot be held morally or legally responsible, because it has no intentions or conscience. Statistical pattern matching can predict outcomes, but it cannot take ownership of them. For example, when a judge sentences someone, society needs a person who can justify and answer for the decision.

(2) Lived empathy. A doctor delivering a terminal diagnosis understands fear and loss because they have experienced being human. AI can imitate empathic language by predicting which words usually comfort people, but it does not feel anything. Patients can often sense the difference, and genuine care depends on real shared experience.

(3) Navigating ambiguous value trade-offs. Examples: how to divide a limited budget between a school and a hospital, or whether to prioritize privacy or safety. There is no single correct answer in the data. These choices depend on values, culture and context that people must debate. Pattern matching can only reproduce past decisions, including their biases, and cannot decide what we should value.
(Embodied common sense is another example: humans learn how the physical world works by living in it, while models learn only from data.)

3.2 Designing Human-AI Collaboration: The Physician
System: an AI-assisted diagnosis workflow with a doctor in the loop.

AI responsibilities:
- Read scans, lab results and records, and flag abnormalities.
- Suggest possible diagnoses with probabilities, and show which evidence led to them.
- Check drug interactions and match the patient with relevant clinical guidelines.
- Handle paperwork such as drafting notes, which reduces the doctor's workload.
- Monitor patient data and send alerts.

Physician responsibilities:
- Talk to the patient, take the history and perform the physical examination.
- Review the AI's suggestions critically and make the final diagnosis.
- Decide on treatment together with the patient, based on the patient's values and circumstances.
- Take legal and ethical responsibility for the decision.
- Override the AI whenever their clinical judgment says so.

Safeguards: the AI shows its confidence and its reasons, the doctor must review any high-risk case, the system is audited regularly for bias and errors, and the doctor's overrides are recorded to improve the model.

Justification: this uses AI where it is strongest (speed, scale and pattern recognition) and keeps humans where AI is weakest (accountability, empathy, and weighing values). The result is more accurate and faster than either alone. It also prevents automation bias, where people trust the machine blindly, because the doctor remains the decision maker.
