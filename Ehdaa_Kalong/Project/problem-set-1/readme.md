Decision Trees in Machine Learning

Student Name: Ehdaa Kalong 
Student ID:682431009

1. Introduction
Machine Learning is a branch of Artificial Intelligence (AI) that enables computers to learn patterns from data and make predictions or decisions without being explicitly programmed for every situation.

One of the algorithms used in Machine Learning is the Decision Tree. It is a supervised learning algorithm that makes predictions by learning a sequence of decision rules from training data.

This project explores how Decision Trees work, their main components, learning process, practical implementation, advantages, disadvantages, and real-world applications.

2. What Is a Decision Tree?
A Decision Tree is a supervised Machine Learning algorithm that uses a tree-like structure to make decisions and predictions.

It works by asking a series of questions about the input data. Each answer determines which path to follow until the model reaches a final prediction.

Decision Trees can be used for two main tasks:

Classification: Predicting categories, such as Spam or Not Spam.
Regression: Predicting numerical values, such as house prices or temperatures.
3. Main Components of a Decision Tree
A Decision Tree consists of several important components:

Root Node: The first question and starting point of the tree.
Decision Node: A node that asks a question and divides the data into smaller groups.
Branch: A path representing a possible outcome of a decision.
Leaf Node: The final node containing the prediction. It does not have additional branches.
These components work together to create a sequence of decisions that leads to a prediction.

4. How Does a Decision Tree Work?
A Decision Tree learns from existing training data and uses the learned patterns to make predictions on new data.

The general process is:

Receive training data containing input features and their corresponding answers.
Examine the data to find useful questions that divide it into groups.
Select a question that provides a good separation between the groups.
Repeat this process to create additional decision nodes and branches.
Stop splitting when a stopping condition is reached.
Use the resulting tree to predict outcomes for new data.
For example, a Decision Tree could predict whether a person will play football based on weather conditions and temperature.

5. How Does a Decision Tree Choose Questions?
A Decision Tree uses measurements to evaluate how effectively a question separates the data.

Two important measurements are:

Gini Impurity
Gini Impurity measures how mixed the classes are within a group.

A lower Gini value indicates a purer group.
A value of zero means all examples in the group belong to the same class.
The formula is:

Gini = 1 - Σ(pᵢ²)

Where pᵢ represents the proportion of examples belonging to class i.

Entropy
Entropy measures the uncertainty or disorder within a group.

Lower entropy means less uncertainty.
Entropy is zero when all examples belong to one class.
The formula is:

Entropy = -Σ(pᵢ × log₂(pᵢ))

Decision Trees can use these measurements to select useful splits. Gini Impurity and Entropy are commonly used criteria for classification trees.

6. Practical Example
Consider a dataset containing the number of hours students study and their results.

Study Hours	Result
1	Fail
2	Fail
3	Fail
5	Pass
6	Pass
7	Pass
A Decision Tree can learn patterns from this dataset and use them to predict the result of a student who studies for a different number of hours.

This is a classification problem because the output belongs to one of two categories: Pass or Fail.

7. Python Implementation
The following example uses Python and the Scikit-Learn library to create and train a Decision Tree classifier.

Install the required library
pip install scikit-learn
Python code
from sklearn.tree import DecisionTreeClassifier

# Training data
X = [[1], [2], [3], [5], [6], [7]]
y = ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]

# Create the Decision Tree model
model = DecisionTreeClassifier(random_state=42)

# Train the model
model.fit(X, y)

# Predict the result for a new student
prediction = model.predict([[4]])

# Display the prediction
print(prediction)
Explanation
DecisionTreeClassifier() creates a classification model.
X contains the input features (study hours).
y contains the expected output labels (Pass or Fail).
model.fit(X, y) trains the model using the training data.
model.predict([[4]]) predicts the result for a student who studies for four hours.
The model uses the patterns learned during training to generate a prediction for new data.

8. Advantages and Disadvantages
Advantages
Easy to understand and interpret.
Can be used for both classification and regression.
Requires relatively little data preprocessing.
Can handle numerical and categorical features when appropriately encoded or supported by the implementation.
Disadvantages
Can overfit the training data, especially when the tree becomes too deep.
Small changes in training data can produce a different tree.
Complex trees can become difficult to interpret.
A single Decision Tree may perform less accurately than ensemble methods on some datasets.
9. Real-World Applications
Decision Trees are used in different industries and applications:

Banking: Evaluating loan applications and predicting credit risk.
Healthcare: Supporting the classification of patient risk.
Email Systems: Classifying emails as Spam or Not Spam.
E-commerce: Predicting customer preferences and purchasing behavior.
Business: Supporting decisions based on customer and business data.
10. What I Learned
Through this project, I learned that Decision Trees are supervised Machine Learning algorithms that make predictions using a sequence of questions and decision rules.

I also learned the difference between classification and regression, the roles of Root Nodes, Decision Nodes, Branches, and Leaf Nodes, and how training data is used to build a model.

Additionally, I learned about Gini Impurity and Entropy, which help a Decision Tree select useful splits, and how to create a basic Decision Tree classifier using Python and Scikit-Learn.

11. AI Tools Used
ChatGPT (OpenAI) was used as a learning assistant throughout this project to:

Understand Decision Tree concepts.
Clarify technical terminology.
Explore practical examples.
Understand the Python implementation.
Organize and review the project documentation.
12. References
Géron, A. (2019). Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow: Concepts, Tools, and Techniques to Build Intelligent Systems (2nd Edition). O'Reilly Media.
Scikit-Learn Documentation: https://scikit-learn.org/stable/modules/tree.html
