
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


# Load dataset
iris = load_iris()

X = iris.data
y = iris.target


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Train model
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)


# Predictions
predictions = model.predict(X_test)


# Calculate evaluation metrics
accuracy = accuracy_score(y_test, predictions)

precision = precision_score(
    y_test, predictions, average="weighted"
)

recall = recall_score(
    y_test, predictions, average="weighted"
)

f1 = f1_score(
    y_test, predictions, average="weighted"
)

matrix = confusion_matrix(y_test, predictions)


# Display results
print("ML MODEL EVALUATION")
print("Model: Logistic Regression")

print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1 Score: {f1:.4f}")

print("Confusion Matrix:")
print(matrix.tolist())
