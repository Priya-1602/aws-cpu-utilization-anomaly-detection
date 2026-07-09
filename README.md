# AWS EC2 CPU Utilization Anomaly Detection

A serverless machine learning solution that detects anomalous CPU utilization in Amazon EC2 instances using **AWS Lambda**, **Amazon CloudWatch**, **Isolation Forest**, and **Amazon SNS**.

---

## AWS Services Used

- **Amazon EC2** – Hosts the compute instances being monitored.
- **Amazon CloudWatch** – Collects CPU utilization metrics.
- **AWS Lambda** – Executes the anomaly detection logic.
- **Amazon SNS** – Sends email notifications when anomalies are detected.
- **AWS IAM** – Manages permissions for Lambda to access AWS services.

---

## Architecture

<p align="center">
  <img src="architecture.png" width="950">
</p>

---

## Workflow

1. AWS Lambda retrieves all running EC2 instances.
2. CloudWatch provides CPU Utilization metrics for each instance.
3. The metrics are converted into a Pandas DataFrame.
4. Isolation Forest analyzes the CPU utilization data.
5. The model identifies anomalous CPU readings and assigns anomaly scores.
6. AWS Lambda generates an anomaly report.
7. Amazon SNS sends the report via email to subscribed users.

---

## Features

- Serverless architecture using AWS Lambda
- Automatic EC2 instance discovery
- CloudWatch metric collection
- Machine Learning based anomaly detection
- Isolation Forest algorithm
- Automatic email notifications using SNS
- Supports monitoring multiple EC2 instances

---

## Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Cloud Platform | AWS |
| Compute | AWS Lambda |
| Monitoring | Amazon CloudWatch |
| Compute Resources | Amazon EC2 |
| Notification | Amazon SNS |
| IAM | AWS IAM |
| Machine Learning | Isolation Forest |
| Libraries | boto3, pandas, scikit-learn |

---

## Machine Learning

- Algorithm: Isolation Forest
- Learning Type: Unsupervised Learning
- Feature Used: CPU Utilization
- Output: Normal / Anomaly
- Decision Metric: Anomaly Score

---

## Project Structure

```text
aws-cpu-utilization-anomaly-detection/
│
├── lambda_function.py
├── requirements.txt
├── architecture.png
├── sample-output.png
├── README.md
└── .gitignore
```

---

## Sample Output

<p align="center">
  <img src="sample-output.png" width="900">
</p>

---

## Getting Started

### Clone Repository

```bash
git clone https://github.com/<your-username>/aws-cpu-utilization-anomaly-detection.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Deploy

1. Create an AWS Lambda function.
2. Upload `lambda_function.py`.
3. Install dependencies from `requirements.txt`.
4. Create an Amazon SNS Topic.
5. Subscribe an email endpoint.
6. Configure the Lambda execution role with:
   - Amazon EC2 (Read)
   - Amazon CloudWatch (Read)
   - Amazon SNS (Publish)
7. Execute the Lambda function.

---

## Future Enhancements

- Memory utilization anomaly detection
- Disk utilization monitoring
- Network utilization monitoring
- EventBridge scheduling
- Historical anomaly storage
- CloudWatch Dashboard integration
- Severity-based alerts

---

## Skills Demonstrated

- AWS Lambda
- Amazon EC2
- Amazon CloudWatch
- Amazon SNS
- AWS IAM
- Machine Learning
- Isolation Forest
- Python
- Pandas
- boto3
- Serverless Computing
- Infrastructure Monitoring

---

## Author

**Priya Dharshini**

AI & Python Developer | AWS | Machine Learning | Generative AI
