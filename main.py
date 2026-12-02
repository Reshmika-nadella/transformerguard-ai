import numpy as np
from sklearn.ensemble import IsolationForest

print("TRANSFORMERGUARD AI")
print("------------------------------")

# Generate simulated sensor readings
temperature = np.random.normal(65, 5, 100)
current = np.random.normal(10, 1, 100)
vibration = np.random.normal(2, 0.3, 100)

# Add three unusual readings for testing
temperature[10] = 100
current[25] = 20
vibration[40] = 8

# Combine sensor readings
sensor_data = np.column_stack((
    temperature, current, vibration
))

# Train anomaly detection model
model = IsolationForest(
    contamination=0.05,
    random_state=42
)

model.fit(sensor_data)

# Detect unusual readings
predictions = model.predict(sensor_data)

print("\nAI ANOMALY DETECTION RESULTS")

for i in range(100):
    if predictions[i] == -1:
        print(
            f"Reading {i+1}: ALERT! "
            f"Temperature={temperature[i]:.2f}°C, "
            f"Current={current[i]:.2f}A, "
            f"Vibration={vibration[i]:.2f}mm/s"
        )

print("\nAI analysis completed.")
