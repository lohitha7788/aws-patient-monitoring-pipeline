									Real Time Patient Monitoring Pipeline

This repository contains my AWS Data Engineering Portfolio
 
Project 1: 
A real time patient monitoring pipeline built using AWS IoT and serverless technologies. The pipeline ingests processes, stores, and visualizes patient vital signs data to enable real time clinical alerting, historical trend analysis, and regulatory compliant data storage.

Objective:
Build a real-time patient monitoring pipeline leveraging AWS services to:

Detect deteriorating patients and trigger alerts in under 10 seconds
	•	IoT Core receives MQTT messages every 5 seconds from 50 devices
	•	Kinesis Data Streams ingests all vitals in real time with 2 shards
	•	Flink SQL continuously evaluates every record against clinical thresholds
	•	Lambda triggers SNS email and SMS notification immediately on breach
	•	End-to-end latency from device to alert is under 10 seconds
Replace manual threshold checks with automated clinical alerting
	•	Flink SQL detects threshold breaches in real time
	•	Lambda publishes SNS email/SMS alerts automatically
	•	No manual checking needed — alerts fire within 10 seconds
Enable historical trend analysis for clinical review boards
	•	All raw vitals stored in S3 partitioned by ward/date/hour
	•	Glue ETL computes rolling averages per patient
	•	5 Athena saved queries for clinical data review
	•	QuickSight dashboard shows trends over time
Build audit-compliant data storage for regulatory reporting
	•	DynamoDB stores all alert history with 90-day TTL
	•	S3 stores all raw vitals with versioning enabled
	•	All data partitioned and catalogued in Glue Data Catalog
	•	Athena queries provide full audit trail

Key Outcomes:
Alert latency reduced from minutes to under 10 seconds
50 IoT devices across 12 wards monitored continuously
Scalable serverless architecture using AWS IoT Core, Kinesis, Lambda, Glue, Athena, and QuickSight	

Deliverables:
Working IoT - Kinesis - S3/DynamoDB pipeline
Flink SQL alert application
Glue ETL job (PySpark)
Athena schema + 5 saved queries
QuickSight dashboard
Architecture diagram
README with setup instructions
System Architecture:
(Architecture Diagram.drawio.png)

QuickSight dashboard:
(QuickSightDashbord.png)

Prerequisites:
AWS account with access to IoT Core, Kinesis, Lambda, Glue, Athena, S3, DynamoDB, SNS, and IAM
Python 3.12 for Lambda functions and device simulation
boto3 and paho-mqtt Python libraries
AWS CLI configured with non-root IAM credentials

Data Ingestion: AWS IoT Core + Kinesis
IoT Core topic rule: HospitalVitalsToKinesis routes MQTT messages to Kinesis
Kinesis Data Stream: patient-vitals-stream (2 shards, 24hr retention)
Python simulator: simulator.py sends vitals data every 5 seconds for 50 devices across 12 wards

Stream Processing: Kinesis Data Analytics (Apache Flink)
Flink SQL application: vitals-alert-processor running in Studio notebook
Reads from patient-vitals-stream in real time
Detects threshold breaches (heart rate, SpO2, blood pressure, temperature)
Writes critical alerts to patient-alerts-stream

Alerting: AWS Lambda + SNS + DynamoDB
Lambda function: publish-patient-alert triggered by patient-alerts-stream
Publishes alert notifications via SNS to email and SMS
Writes alert history to DynamoDB with 90-day TTL for audit compliance

Storage: Amazon S3 + Lambda
Lambda function: vitals-to-s3 writes raw vitals to S3
Partitioned by ward/year/month/day/hour for efficient querying
Three storage zones: raw, curated, archived

Data Catalog: AWS Glue
Glue Crawler: raw-vitals-crawler,fhir-batch-crawler runs every 15 minutes
Registers schema in Glue Data Catalog: vitals_db
Glue ETL PySpark job joins vitals with FHIR patient admission records
Computes rolling averages and writes enriched Parquet to curated zone

Analytics: Amazon Athena
Queries enriched Parquet data directly from S3
5 saved queries: critical vitals, ward averages, alert frequency,rolling trends, diagnosis summary

Visualization: Amazon QuickSight
SPICE dataset refreshed every 30 minutes
Dashboard: Hospital Patient Monitoring Dashboard
4 visuals: Ward Vitals Heatmap, Alert Frequency Over Time, Alert Count by Ward and SLA compliance

Data Flow:
1. Ingestion: Python simulator publishes vitals JSON via MQTT to IoT Core - routed to Kinesis Data Stream
2. Processing: Flink SQL reads stream in real time, detects threshold breaches, writes alerts to patient-alerts-stream
3. Alerting: Lambda reads alerts - publishes SNS email/SMS - writes to DynamoDB alert history
4. Storage: Lambda writes all raw events to S3 partitioned by ward/date/hour
5. Enrichment: Glue ETL joins vitals with FHIR records, computes rolling averages, writes Parquet to curated S3 zone
6. Analytics: Athena queries curated Parquet with SQL
7. Visualization: QuickSight dashboard published.Dashboard includes ward vitals heatmap, alert frequency trends, and alert count by ward across all 12 wards. 

Alert Thresholds:
Heart Rate : 60-100 bpm Normal, < 50 or > 120 bpm 
SpO2 : >= 95% , < 92% 
Systolic BP : 90-140 mmHg , < 85 or > 160 mmHg 
Temperature : 36.5-37.5°C , < 36.0 or > 39.5°C 

Security & Compliance:
Encryption: Kinesis streams encrypted with AWS managed keys; S3 buckets use SSE-S3
IAM Roles: Least privilege dedicated roles per service
DynamoDB TTL: Alert records auto deleted after 90 days
Audit Trail: All alerts stored in DynamoDB for regulatory reporting

Monitoring & Data Quality:
CloudWatch: Centralized logging for Lambda and Glue job runs
Glue Job Bookmarks: Prevents reprocessing of already ingested files
Athena Saved Queries: 5 validated queries for clinical data review

Environment Variables:
IOT_ENDPOINT:your-iot-endpoint.iot.ca-central-1.amazonaws.com
BUCKET_NAME:your-s3-bucket-name
SNS_TOPIC_ARN:arn:arn:aws:sns:ca-central-1:your-account-id:patient-critical-alerts
AWS_REGION:ca-central-1

Running the Simulator:
bash
pip install boto3 paho-mqtt
python simulator.py

Results

	•	Achieved alert latency under 10 seconds from event to SNS notification
	•	Built fully automated real time pipeline with zero manual intervention
	•	Delivered clinical dashboard monitoring 50 patients across 12 wards
	•	Implemented audit-compliant storage meeting regulatory requirements
	
Cost Estimate:
Kinesis Data Streams (2 shards): ~$21.90/month
Kinesis Data Analytics Studio: ~$0.44/DPU-hr while running
AWS IoT Core (50 devices): ~$1.50/month
AWS Lambda (2 functions): Free tier
Amazon S3 (raw + curated): ~$0.023/GB/month
AWS Glue ETL (G.1X, 2 workers): ~$0.44/DPU-hr per run
Amazon Athena: ~$5.00/TB scanned
Amazon DynamoDB: Free tier
Amazon SNS: ~$0.50/month
Amazon QuickSight: ~$9.00/user/month
