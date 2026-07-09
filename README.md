# AWS EC2 CPU Utilization Anomaly Detection using Machine Learning

## Project Overview

This project implements a serverless anomaly detection pipeline for monitoring Amazon EC2 CPU utilization using AWS CloudWatch metrics and the Isolation Forest machine learning algorithm.

The solution continuously retrieves CPU utilization metrics from running EC2 instances, preprocesses the collected data, applies an unsupervised anomaly detection model, and automatically notifies administrators through Amazon SNS whenever abnormal CPU utilization patterns are detected.

The architecture is completely serverless and leverages native AWS services, making it scalable, cost-efficient, and suitable for real-time infrastructure monitoring.

---

# Problem Statement

Cloud infrastructure generates a large volume of monitoring metrics every minute. Identifying abnormal CPU utilization manually becomes difficult as the number of EC2 instances increases.

Traditional threshold-based monitoring only detects predefined limits (for example CPU > 90%) and may fail to identify unusual CPU behavior that does not cross a static threshold.

This project addresses the problem by using an Isolation Forest model that learns the normal CPU utilization pattern and identifies statistically unusual observations without requiring labelled training data.

---

# Solution Architecture

The solution consists of the following AWS services:

Amazon EC2
↓
Amazon CloudWatch
↓
AWS Lambda
↓
Isolation Forest Model
↓
Amazon SNS
↓
Email Notification

---

# Workflow

### Step 1 – EC2 Monitoring

The solution retrieves all currently running Amazon EC2 instances using the EC2 DescribeInstances API.

Only instances in the Running state are selected for monitoring.

---

### Step 2 – CloudWatch Metric Collection

AWS Lambda retrieves CPUUtilization metrics from Amazon CloudWatch.

Configuration:

- Metric Namespace: AWS/EC2
- Metric: CPUUtilization
- Statistics: Average
- Time Window: Last 1 Hour
- Collection Interval: 5 Minutes

Each CloudWatch datapoint contains

- Timestamp
- Average CPU Utilization

---

### Step 3 – Data Preprocessing

The collected CloudWatch datapoints are converted into a Pandas DataFrame.

The data is sorted chronologically to preserve temporal ordering before model training.

Only the Average CPU Utilization column is used as the machine learning feature.

---

### Step 4 – Machine Learning Model

The project uses the Isolation Forest algorithm available in Scikit-learn.

Isolation Forest is an unsupervised anomaly detection algorithm that isolates observations using randomly generated decision trees.

Observations requiring fewer splits to isolate are considered anomalous because they are statistically different from the majority of the dataset.

Configuration:

- Algorithm: Isolation Forest
- Random State: 42
- Contamination: 0.1

---

### Step 5 – Anomaly Detection

The trained model predicts every CPU utilization datapoint as either

- Normal
- Anomaly

Additionally, the model generates an anomaly score using the decision_function() API.

Lower (more negative) scores indicate observations with higher anomaly confidence.

---

### Step 6 – Alert Generation

Whenever anomalies are detected, AWS Lambda generates a structured report containing

- EC2 Instance ID
- Total datapoints analysed
- Number of anomalies detected
- Complete CPU utilization history
- Detected anomalous CPU readings
- Anomaly scores

---

### Step 7 – Notification

The generated report is published to an Amazon SNS Topic.

SNS delivers the notification through email, enabling administrators to investigate abnormal CPU behaviour immediately.

---

# Machine Learning Details

Algorithm

Isolation Forest

Learning Type

Unsupervised Learning

Feature Used

CPU Utilization

Output Classes

- Normal
- Anomaly

Decision Metric

Isolation Forest Decision Function

---

# AWS Services Used

- Amazon EC2
- Amazon CloudWatch
- AWS Lambda
- Amazon SNS
- AWS IAM

---

# Technologies

- Python
- boto3
- pandas
- scikit-learn

---

# Repository Structure

```
aws-cpu-utilization-anomaly-detection/

├── lambda_function.py
├── requirements.txt
├── architecture.png
├── sample-output.png
├── README.md
└── .gitignore
```

---

# Sample Output

The generated email report contains

- Instance ID
- Total datapoints analysed
- Number of anomalies detected
- CPU utilization history
- Detected anomalous observations
- Isolation Forest anomaly scores

---

# Future Enhancements

- Monitor Memory and Disk Utilization
- Multi-instance anomaly dashboard
- EventBridge scheduling
- DynamoDB anomaly history
- CloudWatch Dashboard integration
- Severity-based alerting
- Multi-metric anomaly detection

---

# Skills Demonstrated

- AWS Lambda
- Amazon CloudWatch
- Amazon EC2
- Amazon SNS
- Machine Learning
- Isolation Forest
- Python
- Pandas
- boto3
- Serverless Computing
- Infrastructure Monitoring
