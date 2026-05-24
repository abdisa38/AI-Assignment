import os
import pickle
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

DIR = os.path.dirname(os.path.abspath(__file__))

X_train = pd.read_csv(os.path.join(DIR, "X_train.csv"))
X_test  = pd.read_csv(os.path.join(DIR, "X_test.csv"))
y_train = pd.read_csv(os.path.join(DIR, "y_train.csv")).squeeze()
y_test  = pd.read_csv(os.path.join(DIR, "y_test.csv")).squeeze()

model = LinearRegression()
model.fit(X_train, y_train)

y_pred   = model.predict(X_test)
mae      = mean_absolute_error(y_test, y_pred)
rmse     = np.sqrt(mean_squared_error(y_test, y_pred))
r2       = r2_score(y_test, y_pred)
accuracy = np.mean(np.abs(y_test.values - y_pred) <= 5) * 100

print(f"MAE      : {mae:.4f}")
print(f"RMSE     : {rmse:.4f}")
print(f"R²       : {r2:.4f}")
print(f"Accuracy : {accuracy:.2f}%")

with open(os.path.join(DIR, "model.pkl"), "wb") as f:
    pickle.dump(model, f)
