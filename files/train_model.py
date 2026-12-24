import sqlite3 as sql
import pandas as pd #import libraries
from sklearn.metrics import confusion_matrix
import joblib

conn =sql.connect("data/clarity.db")
df = pd.read_sql ("SELECT * FROM analytics", conn)

df["sex"] = df["sex"].map({"M": 0, "F": 1})

print(df.head())

X = df[["age", "distance_km", "wait_time_minutes"]]
y = df["no_show"]

print(X.head())
print(y.head())

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(X_train.shape)
print(X_test.shape)

from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier(max_depth=3,class_weight="balanced", random_state=42)
model.fit(X_train, y_train) #fit is the word scikit-learn uses for “learn from this data.”
print("Model trained!")

from sklearn.metrics import accuracy_score #“from scikit-learn, bring in the tool that calculates a score.”
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print("Accuracy:", accuracy)
print("Lazy guesser:", 1 - y_test.mean())
print("Predicted no-shows:", predictions.sum())
print("Real no-shows:", y_test.sum())
print(confusion_matrix(y_test, predictions))
joblib.dump(model, "no_show_model.joblib")
print("Model saved!")