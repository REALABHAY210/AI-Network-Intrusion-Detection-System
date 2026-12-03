 AI Network Intrusion Detection System

-Project Overview

The AI Network Intrusion Detection System (IDS) is a machine learning-based cybersecurity application designed to analyse network traffic, identify suspicious activities and detect potential network intrusions.

The system uses supervised and unsupervised machine learning algorithms, including Random Forest and Isolation Forest, to analyse network traffic datasets and identify malicious or abnormal behaviour.

A Flask-based web interface allows users to upload network traffic datasets in CSV format and analyse detection results through visual representations.

-Objectives

- Detect suspicious and malicious network activities.
- Identify anomalies in network traffic using machine learning.
- Classify network traffic using trained ML models.
- Provide a user-friendly interface for network traffic analysis.
- Demonstrate practical applications of artificial intelligence in cybersecurity.

-Key Features

- CSV-based network traffic analysis.
- Machine learning-based intrusion detection.
- Anomaly detection using Isolation Forest.
- Traffic classification using Random Forest.
- Data preprocessing and feature selection.
- Network traffic visualisation.
- Flask-based web interface.
- Reusable trained machine learning models.
- Modular Python-based architecture.

-Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Frontend | HTML, CSS |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| ML Algorithms | Random Forest, Isolation Forest |
| Model Storage | Joblib |
| Development Environment | Visual Studio Code |
| Version Control | Git, GitHub |

-Machine Learning Models

-1. Isolation Forest

Isolation Forest is an unsupervised machine learning algorithm used to identify abnormal patterns in network traffic.

- Detects unusual network behaviour.
- Identifies potential anomalies without requiring labelled attack data.
- Helps distinguish normal and suspicious network activities.

-2. Random Forest

Random Forest is a supervised machine learning algorithm that combines multiple decision trees to perform classification.

- Learns patterns from labelled network traffic datasets.
- Classifies network traffic based on learned features.
- Supports intrusion detection through ensemble learning.

-3. Standard Scaler

StandardScaler is used to standardise numerical features during data preprocessing, where required by the trained model.

-System Workflow

1. The user uploads a network traffic dataset in CSV format.
2. The system reads and preprocesses the dataset.
3. Relevant numerical features are extracted.
4. The trained machine learning models analyse network traffic.
5. Suspicious activities and anomalies are identified.
6. Detection results are processed and visualised.
7. The results are displayed through the web interface.

-Project Structure

```
AI-Network-Intrusion-Detection-System/
│
├── models/
│   ├── feature_names.joblib
│   ├── isolation_forest.joblib
│   ├── random_forest_classifier.joblib
│   └── standard_scaler.joblib
│
├── static/
│   └── style.css
│
├── templates/
│   ├── results.html
│   └── upload.html
│
├── data/
├── uploads/
│
├── app.py
├── graphs.py
├── train_iso_from_benign.py
├── train_models_2.py
├── requirements.txt
├── .gitignore
└── README.md
```

-Dataset

The project uses network traffic datasets associated with UNSW-NB15 and NetFlow-based network intrusion detection research.

The datasets contain network flow features representing normal and malicious network activities.

Dataset preprocessing includes:

- Handling missing values.
- Selecting numerical features.
- Processing traffic labels.
- Feature standardisation where applicable.
- Preparing data for machine learning models.

Large datasets are excluded from this repository due to storage limitations. Users must obtain the appropriate datasets and configure their paths before training the models.

-Installation and Setup

-1. Clone the Repository

```bash
git clone https://github.com/REALABHAY210/AI-Network-Intrusion-Detection-System.git
cd AI-Network-Intrusion-Detection-System
```

-2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\activate
```

For Linux or macOS:

```bash
source .venv/bin/activate
```

-3. Install Dependencies

```bash
pip install -r requirements.txt
```

-4. Prepare the Dataset and Models

Download the required network traffic datasets and configure the dataset paths in the training scripts.

Train the Isolation Forest model:

```bash
python train_iso_from_benign.py
```

Train the classification model:

```bash
python train_models_2.py
```

Ensure that the required model files are available inside the `models` directory before starting the application.

-5. Run the Application

```bash
python app.py
```

Open the local URL displayed in the terminal. The default Flask address is:

```
http://127.0.0.1:5000
```

-6. Analyse Network Traffic

- Upload a compatible CSV network traffic dataset.
- Submit the dataset for analysis.
- View the intrusion detection and anomaly analysis results.

-Applications

- Network security monitoring.
- Intrusion detection research.
- Network anomaly analysis.
- Cybersecurity education.
- Machine learning-based security research.
- Security Operations Centre (SOC) research prototypes.

-Learning Outcomes

During the development of this project, practical experience was gained in:

- Python application development.
- Flask backend development.
- Machine learning model training.
- Supervised and unsupervised learning.
- Data preprocessing and feature engineering.
- Network traffic analysis.
- Cybersecurity and intrusion detection fundamentals.
- Model serialisation using Joblib.
- Data visualisation.
- Frontend and backend integration.
- Git and GitHub version control.

-Limitations

- The application primarily analyses uploaded network traffic datasets rather than live network traffic.
- Detection performance depends on the quality and relevance of the training dataset.
- Large trained models and datasets may require separate downloads or local training.
- The system is an educational prototype and is not intended to replace production-grade security monitoring solutions.

-Future Scope

- Real-time network packet monitoring.
- Integration with live network traffic capture tools.
- Deep learning-based intrusion detection.
- Automated security alerts.
- AI-generated threat analysis reports.
- Integration with SIEM platforms.
- Cloud-based deployment.
- Advanced security monitoring dashboards.

-Training and Internship

This project is associated with practical learning in AI for Cybersecurity during summer training at C-DAC Mohali.

The project demonstrates the application of machine learning techniques to network security and intrusion detection.

-Author

Abhay Partap Singh

B.Tech Computer Science and Engineering  
Amity University Punjab

- GitHub: https://github.com/REALABHAY210
- LinkedIn: https://linkedin.com/in/abhay-partap-singh-4b864530b

-Disclaimer

This project is developed for educational, research and authorised cybersecurity analysis purposes only.

Users should analyse only datasets and network traffic they are authorised to access.
