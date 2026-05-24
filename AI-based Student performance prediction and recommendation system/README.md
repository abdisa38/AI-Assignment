# AI-based Student Performance Prediction and Recommendation System

This project is a Flask web app that predicts a student's performance score and returns grade-based recommendations.

## What's included

- `app.py` starts the web app.
- `predict.py` loads the trained model and makes a prediction.
- `recommend.py` turns the predicted score into a grade and tips.
- `database.py` stores predictions in `predictions.db`.
- `templates/index.html` and `templates/result.html` provide the UI.
- The ZIP already includes the trained artifacts: `model.pkl`, `scaler.pkl`, and `feature_cols.pkl`.

## Run locally

1. Open a terminal in this folder.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the app:

```bash
python app.py
```

4. Open the local URL printed by Flask, usually `http://127.0.0.1:5000/`.

## Rebuild the model

Only do this if you have the raw dataset file `student_performance_prediction_dataset-2.csv` in the parent folder of this project.

```bash
python preprocess.py
python train.py
```
