
# Problem Set 3: Challenges and Evaluation of Machine Learning

## 1. Insufficient Training Data

Machine Learning algorithms need enough training data to learn patterns correctly. If the training data is too small, the model may not learn enough information to make accurate predictions.

For example, an image recognition system may have difficulty identifying different types of animals if it is trained using only a few images.

## 2. Poor Quality Data

Poor quality data can negatively affect the performance of a Machine Learning model.

Data may contain errors, missing values, or outliers. These problems can make it difficult for the algorithm to learn correctly.

Therefore, cleaning and preparing the data is an important part of Machine Learning.

## 3. Irrelevant Features

A feature is an attribute or piece of information used by a Machine Learning model.

Irrelevant features do not provide useful information for learning. Using too many irrelevant features can make the model less effective.

Feature selection helps identify the most useful features for training.

## 4. Overfitting

Overfitting happens when a Machine Learning model performs very well on its training data but does not perform well on new data.

This usually happens when the model is too complex and learns unnecessary details or noise from the training data.

Some ways to reduce overfitting include:
- Collecting more training data.
- Using a simpler model.
- Reducing noise in the data.
- Applying regularization.

## 5. Training Set and Test Set

A training set is the data used to teach a Machine Learning model. The algorithm uses this data to learn patterns and find suitable model parameters.

A test set is separate data used to evaluate how well the trained model performs on new examples.

Using separate training and test sets helps estimate whether a model can generalize to unseen data.

## 6. Validation Set

A validation set is used to compare different models and select the best one.

It also helps adjust hyperparameters, which are settings used by the learning algorithm.

The test set should not be repeatedly used to select models or tune hyperparameters because this can lead to an overly optimistic evaluation.
