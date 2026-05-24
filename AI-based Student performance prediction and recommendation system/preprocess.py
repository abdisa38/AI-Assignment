import os
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = pd.read_csv(os.path.join(BASE, "student_performance_prediction_dataset-2.csv"), nrows=100_000)

df.drop(columns=["student_id", "grade_category", "pass_fail", "group_study_hours", "screen_time"], inplace=True)

for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())
for col in df.select_dtypes(include="str").columns:
    df[col] = df[col].fillna(df[col].mode()[0])

le = LabelEncoder()
for col in df.select_dtypes(include="str").columns:
    df[col] = le.fit_transform(df[col])

X = df.drop(columns=["final_grade"])
y = df["final_grade"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled  = scaler.transform(X_test)

out = os.path.dirname(os.path.abspath(__file__))
pd.DataFrame(X_train_scaled, columns=X_train.columns).to_csv(os.path.join(out, "X_train.csv"), index=False)
pd.DataFrame(X_test_scaled,  columns=X_test.columns ).to_csv(os.path.join(out, "X_test.csv"),  index=False)
y_train.to_csv(os.path.join(out, "y_train.csv"), index=False)
y_test.to_csv( os.path.join(out, "y_test.csv"),  index=False)

with open(os.path.join(out, "scaler.pkl"), "wb") as f:
    pickle.dump(scaler, f)
with open(os.path.join(out, "feature_cols.pkl"), "wb") as f:
    pickle.dump(list(X_train.columns), f)

print("Preprocessing complete.")
