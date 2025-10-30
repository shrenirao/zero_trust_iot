# model/train_model.py
import joblib
from sklearn.ensemble import IsolationForest

# simple dummy model example — not required for the current app, but okay to have
X = [[2], [3], [2.5], [3.2], [2.8]]
model = IsolationForest(contamination=0.1, random_state=42).fit(X)
joblib.dump(model, "model/model.joblib")
print("Done (saved model/model.joblib)")
