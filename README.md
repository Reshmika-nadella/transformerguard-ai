TransformerGuard AI 
Intelligent Transformer Health Monitoring System
Developed by VoltVision

1. Project Overview

TransformerGuard AI is a software-based prototype designed to monitor transformer operating conditions and identify unusual sensor readings using machine learning.
The prototype analyzes temperature, current, and vibration readings using the Isolation Forest anomaly detection algorithm and displays the results through an interactive dashboard.

2. Problem Statement

Transformers are essential components of electrical distribution networks. Unusual operating conditions can go unnoticed without continuous monitoring.
TransformerGuard AI explores an affordable approach to identifying unusual operating patterns and presenting early warning indicators through a simple monitoring dashboard.

3. Proposed Solution

Our prototype provides:
- Simulated transformer sensor readings.
- Machine-learning-based anomaly detection.
- Temperature, current, and vibration monitoring.
- Interactive charts and analytics.
- An alert section for unusual readings.
- An experimental health indicator.

4. Technology Stack
Technology| Purpose
Python| Core programming
NumPy| Numerical operations
Scikit-learn| Isolation Forest
Streamlit| Interactive dashboard
Plotly| Data visualization

5. How It Works

1. Generate simulated temperature, current, and vibration readings.
2. Combine the readings into a sensor dataset.
3. Apply the Isolation Forest algorithm.
4. Identify statistically unusual readings.
5. Display sensor trends and alerts on the dashboard.

6. How to Run the Project

Clone the repository:
git clone https://github.com/Reshmika-nadella/transformerguard-ai.git

Open the project folder:
cd transformerguard-ai

Install dependencies:
pip install numpy scikit-learn streamlit plotly

Run the dashboard:
python -m streamlit run dashboard.py

Open the local URL displayed in the terminal.

7. Testing

The prototype has been manually tested by:
- Running the Python anomaly detection program.
- Launching the Streamlit dashboard.
- Checking sensor metric cards and visualizations.
- Navigating the dashboard sections.
- Verifying that unusual readings appear in the AI alerts section.
Automated tests are a planned improvement.

8. Current Prototype Limitations

- Sensor readings are simulated.
- No physical sensor or transformer hardware is connected.
- The anomaly detection model is experimental.
- The health indicator is not a validated transformer health assessment.
- The prototype does not claim to predict actual transformer failures.

9. Future Improvements

- Integration with real transformer sensors.
- Live sensor data monitoring.
- Improved anomaly detection and validation.
- Historical data analysis.
- Remote monitoring and notifications.

10. AI Tools Used

In the product: Scikit-learn Isolation Forest for anomaly detection.
During development: ChatGPT for coding assistance, debugging and project planning.

---

VoltVision | TransformerGuard AI
An academic software prototype exploring intelligent transformer monitoring using machine learning.