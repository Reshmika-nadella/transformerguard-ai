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

 Generate simulated temperature, current, and vibration readings.
 Combine the readings into a sensor dataset.
 Apply the Isolation Forest algorithm.
 Identify statistically unusual readings.
 Display sensor trends and alerts on the dashboard.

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

9. Automated Testing Results

The TransformerGuard AI anomaly detection model was tested using simulated transformer sensor readings to verify its ability to distinguish normal and abnormal operating conditions.

Test Cases:
Test Case| Temperature| Current| Vibration| Expected Output| Result
Normal Reading| 65°C| 10 A| 2 mm/s| Normal (1)| PASS
Abnormal Reading| 110°C| 25 A| 10 mm/s| Anomaly (-1)| PASS

Test Summary
- Normal sensor readings were correctly classified.
- Extreme abnormal sensor readings were successfully detected.
- Both automated test cases passed successfully.
Testing Framework: Python and Scikit-learn Isolation Forest.
Test File: "test_model.py"

How to Run Tests:
python test_model.py
Testing Note: All tests were conducted using simulated sensor data. The results demonstrate basic anomaly detection functionality and do not establish real-world transformer fault prediction accuracy.

10. ### ElevenLabs AI Voice Alerts

TransformerGuard AI integrates ElevenLabs Text-to-Speech to generate audio warnings when unusual sensor readings are detected.

Features:
- AI-generated voice warnings.
- Manual voice alert generation through the dashboard.
- Audio playback of anomaly notifications.
- API key securely configured using Streamlit Secrets.

Note: Voice alerts are triggered manually by the user. Sensor readings are simulated in this prototype.

11. Live Prototype

Project: TransformerGuard AI
Platform: Streamlit Community Cloud
Public Prototype Link

https://transformerguard-ai-kchbevf6a5mrfexfpvjsnq.streamlit.app/

The prototype provides:

- Interactive transformer monitoring dashboard.
- Temperature, current and vibration visualizations.
- Machine-learning-based anomaly detection.
- AI alert monitoring.
- Experimental transformer health indicator.

Note: The current prototype operates using simulated sensor readings on a laptop. Physical transformer sensors are not connected.

12. Team Details

Team Name: VoltVision
Team Size: 1
Team Member:
- Name: N. Reshmika
- Role: Individual Developer
- Contribution: Project development, Python programming, machine learning implementation, dashboard development, testing and documentation.
- LinkedIn: https://www.linkedin.com/in/nadella-reshmika-90455b38a

13. Future Improvements

- Integration with real transformer sensors.
- Live sensor data monitoring.
- Improved anomaly detection and validation.
- Historical data analysis.
- Remote monitoring and notifications.

14. AI Tools Used

In the product: Scikit-learn Isolation Forest for anomaly detection.
During development: ChatGPT for coding assistance, debugging and project planning.

## Dashboard Screenshots

### 1. Overview Dashboard
![TransformerGuard AI Overview](images/overview.png)

### 2. Sensor Analytics
![Sensor Analytics](images/sensor-analytics.png)

### 3. AI Alerts
![AI Anomaly Detection Alerts](images/ai-alerts.png)

### 4. About Project
![About TransformerGuard AI](images/about-project.png)

![TransformerGuard AI Architecture](images/architecture.png)
---

VoltVision | TransformerGuard AI
An academic software prototype exploring intelligent transformer monitoring using machine learning.