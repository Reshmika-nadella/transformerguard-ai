import numpy as np
from sklearn.ensemble import IsolationForest


def create_model():
    model = IsolationForest(
        contamination=0.05,
        random_state=42
    )
    return model


def test_model_prediction():
    np.random.seed(42)

    temperature = np.random.normal(65, 5, 100)
    current = np.random.normal(10, 1, 100)
    vibration = np.random.normal(2, 0.3, 100)

    temperature[10] = 100
    current[25] = 20
    vibration[40] = 8

    sensor_data = np.column_stack(
        (temperature, current, vibration)
    )

    model = create_model()
    model.fit(sensor_data)

    predictions = model.predict(sensor_data)

    assert len(predictions) == 100
    assert set(predictions).issubset({-1, 1})
    assert -1 in predictions

    print("All model checks passed!")


if __name__ == "__main__":
    test_model_prediction()