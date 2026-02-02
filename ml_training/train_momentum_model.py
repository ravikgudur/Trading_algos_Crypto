# ml_training/train_momentum_model.py
import joblib
from sklearn.ensemble import RandomForestClassifier

from data.trainingdata_prep import prepare_training_data


def main():
    X, y = prepare_training_data("btc_prices.csv")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    joblib.dump(model, "models/momentum_rf.pkl")


if __name__ == "__main__":
    main()
