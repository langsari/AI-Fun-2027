# Problem Set 3: Predictive Analytics & Model Evaluation Workflow (Python & KNIME)

**Student Name:** Abdulaziz Umran  
**Course:** Artificial Intelligence Fundamentals  

---

## Part 1: Data Preparation & Baseline Model in Python

### 1. Environment Activation
Open Anaconda Prompt and activate your dedicated machine learning environment:

```bash
conda activate ai_workspace
```

### 2. Verify Required Libraries
Ensure `scikit-learn` and `seaborn` are available for modeling and visualization:

```bash
conda install scikit-learn pandas numpy seaborn matplotlib
```

### 3. Build a Classification Script
Launch JupyterLab (`jupyter lab`) and run the following Python code to load the Iris dataset, split it into training/testing sets, and train a Random Forest Classifier:

```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = iris.target

# Split data (80% training, 20% testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate predictions
predictions = model.predict(X_test)
print(f"Model Accuracy: {accuracy_score(y_test, predictions) * 100:.2f}%")
print("\nClassification Report:\n", classification_report(y_test, predictions))
```

### 4. Export Updated Environment
Save the exact package versions used in this experiment:

```bash
conda env export --from-history > environment.yml
```

---

## Part 2: Building a Visual Classification Pipeline in KNIME

1. Launch **KNIME Analytics Platform** and open your workspace.
2. Create a new workflow named `PS3_Customer_Churn_Prediction`.
3. Install the **KNIME Machine Learning** extensions if not already present.
4. Restart KNIME to load the new predictive modeling nodes.

---

## Part 3: Hybrid Workflow (Feature Engineering in Python + Scoring in KNIME)

### 1. Workflow Architecture
Connect the following nodes in sequence to combine visual data partitioning with custom Python feature scaling:

**Table Creator $\rightarrow$ Python Script $\rightarrow$ Partitioning $\rightarrow$ Decision Tree Learner $\rightarrow$ Decision Tree Predictor $\rightarrow$ Scorer**

### 2. Sample Customer Dataset
Enter the following sample dataset into the **Table Creator** node:

| Age | Monthly_Spend | Tenure_Months | Churn |
|---|---|---|---|
| 25 | 45.0 | 6 | Yes |
| 42 | 85.5 | 24 | No |
| 31 | 30.0 | 3 | Yes |
| 50 | 110.0 | 36 | No |
| 29 | 50.0 | 12 | No |

### 3. Feature Engineering via Python Script Node
Use the **Python Script** node to calculate the `Total_Estimated_Value` before passing the data to the Decision Tree model:

```python
import pandas as pd

# Load incoming table from KNIME
df = input_table.copy()

# Create a new feature: Total Estimated Value
df["Total_Estimated_Value"] = df["Monthly_Spend"] * df["Tenure_Months"]

# Output the enriched dataset
output_table = df
```

**Expected Enriched Output:**

| Age | Monthly_Spend | Tenure_Months | Churn | Total_Estimated_Value |
|---|---|---|---|---|
| 25 | 45.0 | 6 | Yes | 270.0 |
| 42 | 85.5 | 24 | No | 2052.0 |
| 31 | 30.0 | 3 | Yes | 90.0 |
| 50 | 110.0 | 36 | No | 3960.0 |
| 29 | 50.0 | 12 | No | 600.0 |

Export the completed workflow as `PS3_Customer_Churn_Prediction.knwf`.

---

## Part 4: Conceptual Understanding

### Question 1: Why Split Data into Training and Testing Sets?
Evaluating a machine learning model on the exact same data it was trained on leads to **overfitting**, where the model memorizes specific patterns rather than generalizing to unseen data. Holding out a separate testing set provides an unbiased measure of how well the model will perform in real-world scenarios.

### Question 2: Feature Engineering Importance
Feature engineering transforms raw data into meaningful inputs that highlight underlying patterns for machine learning algorithms. As demonstrated in Part 3, combining `Monthly_Spend` and `Tenure_Months` into `Total_Estimated_Value` gives the Decision Tree a stronger signal to predict customer churn accurately.

### Question 3: Handling Imbalanced Datasets
If a dataset contains $95\%$ non-churners and only $5\%$ churners, standard accuracy becomes misleading because a model predicting "No" every time would still achieve $95\%$ accuracy. To address this, practitioners use metrics like **Precision, Recall, and F1-Score**, or apply resampling techniques such as **SMOTE** (Synthetic Minority Over-sampling Technique) during training.

---

## Conclusion
Integrating Python's rich machine learning ecosystem with KNIME's visual workflow capabilities allows data scientists to prototype rapidly while maintaining full flexibility over custom feature engineering and model evaluation.

## Submission Checklist
- [ ] `PS3_Abdulaziz_Umran.pdf`
- [ ] `environment.yml`
- [ ] `PS3_Customer_Churn_Prediction.knwf`
