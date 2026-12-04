import numpy as np
from sklearn.ensemble import IsolationForest


def test_normal_and_abnormal_readings():
    np.random.seed(42)

    # Generate normal sensor readings
    normal_data = np.column_stack((
        np.random.normal(65, 2, 200),
        np.random.normal(10, 0.5, 200),
        np.random.normal(2, 0.15, 200)
    ))

    # Train the model using normal readings
    model = IsolationForest(
        contamination=0.05,
        random_state=42
    )

    model.fit(normal_data)

    # Test a normal reading
    normal_reading = np.array([[65, 10, 2]])
    normal_result = model.predict(normal_reading)

    # Test an extreme abnormal reading
    abnormal_reading = np.array([[110, 25, 10]])
    abnormal_result = model.predict(abnormal_reading)

    print("NORMAL READING:", normal_result[0])
    print("ABNORMAL READING:", abnormal_result[0])

    assert normal_result[0] == 1, "Normal reading incorrectly flagged!"
    assert abnormal_result[0] == -1, "Abnormal reading not detected!"

    print("\nPASS: Normal reading correctly classified.")
    print("PASS: Abnormal reading correctly detected.")


if __name__ == "__main__":
    test_normal_and_abnormal_readings()
    