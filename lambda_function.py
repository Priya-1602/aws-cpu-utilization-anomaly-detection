"""
AWS EC2 CPU Utilization Anomaly Detection
Description:
This AWS Lambda function monitors CPU utilization of running EC2 instances
using Amazon CloudWatch metrics. It applies the Isolation Forest machine
learning algorithm to detect anomalous CPU usage and sends alerts through
Amazon SNS.
Required Environment Variables:
- SNS_TOPIC_ARN
"""

import os
import boto3
import pandas as pd
from sklearn.ensemble import IsolationForest
from datetime import datetime, timedelta, timezone

# AWS Clients
cloudwatch = boto3.client("cloudwatch")
ec2 = boto3.client("ec2")
sns = boto3.client("sns")

# Environment Variable
TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN")

if not TOPIC_ARN:
    raise ValueError("SNS_TOPIC_ARN environment variable is not configured.")


def lambda_handler(event, context):

    # Last one hour CPU metrics
    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(hours=1)

    # Get all running EC2 instances
    response = ec2.describe_instances(
        Filters=[
            {
                "Name": "instance-state-name",
                "Values": ["running"]
            }
        ]
    )

    instances = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            instances.append(instance["InstanceId"])

    if not instances:
        return {
            "statusCode": 404,
            "body": "No running EC2 instances found."
        }

    results = []

    # Process each EC2 instance
    for instance_id in instances:

        metric_response = cloudwatch.get_metric_statistics(
            Namespace="AWS/EC2",
            MetricName="CPUUtilization",
            Dimensions=[
                {
                    "Name": "InstanceId",
                    "Value": instance_id
                }
            ],
            StartTime=start_time,
            EndTime=end_time,
            Period=300,
            Statistics=["Average"]
        )

        datapoints = metric_response["Datapoints"]

        if not datapoints:
            continue

        # Create DataFrame
        df = pd.DataFrame(datapoints)
        df = df.sort_values("Timestamp")

        # Machine Learning Features
        cpu_usage = df[["Average"]]

        # Isolation Forest Model
        model = IsolationForest(
            contamination=0.1,
            random_state=42
        )

        model.fit(cpu_usage)

        df["Prediction"] = model.predict(cpu_usage)
        df["AnomalyScore"] = model.decision_function(cpu_usage)

        df["Status"] = df["Prediction"].map({
            1: "Normal",
            -1: "Anomaly"
        })

        anomalies = df[df["Prediction"] == -1].copy()

        # Convert timestamp to string
        df["Timestamp"] = df["Timestamp"].astype(str)
        anomalies["Timestamp"] = anomalies["Timestamp"].astype(str)

        # Send SNS alert if anomalies exist
        if not anomalies.empty:

            report = df[
                [
                    "Timestamp",
                    "Average",
                    "Status"
                ]
            ].to_string(index=False)

            anomaly_report = anomalies[
                [
                    "Timestamp",
                    "Average",
                    "AnomalyScore"
                ]
            ].to_string(index=False)

            message = f"""
CPU Utilization Anomaly Detection Report

Instance ID          : {instance_id}
Total Data Points    : {len(df)}
Anomalies Detected   : {len(anomalies)}

==================================================

All CPU Readings

{report}

==================================================

Detected Anomalies

{anomaly_report}
"""

            sns.publish(
                TopicArn=TOPIC_ARN,
                Subject=f"CPU Anomaly Alert - {instance_id}",
                Message=message
            )

        results.append(
            {
                "instance_id": instance_id,
                "total_data_points": len(df),
                "anomalies_detected": len(anomalies)
            }
        )

    return {
        "statusCode": 200,
        "body": results
    }
