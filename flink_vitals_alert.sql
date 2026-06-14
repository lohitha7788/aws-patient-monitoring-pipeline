

%flink.ssql
DROP TABLE IF EXISTS vitals_stream;
DROP TABLE IF EXISTS critical_alerts;

Source table: reads from Kinesis patient-vitals-stream
%flink.ssql
CREATE TABLE vitals_stream (
    patient_id VARCHAR,
    ward_id VARCHAR,
    heart_rate INT,
    spo2 DOUBLE,
    systolic_bp INT,
    diastolic_bp INT,
    temperature DOUBLE,
    epoch_ms BIGINT,
    device_id VARCHAR
) WITH (
    'connector' = 'kinesis',
    'stream' = 'patient-vitals-stream',
    'aws.region' = 'ca-central-1',
    'scan.stream.initpos' = 'LATEST',
    'format' = 'json'
);

Sink table: writes alerts to patient-alerts-stream
%flink.ssql
CREATE TABLE critical_alerts (
    patient_id VARCHAR,
    ward_id VARCHAR,
    alert_type VARCHAR,
    alert_value DOUBLE,
    alert_time TIMESTAMP(3)
) WITH (
    'connector' = 'kinesis',
    'stream' = 'patient-alerts-stream',
    'aws.region' = 'ca-central-1',
    'format' = 'json'
);

Continuous streaming job: detects threshold breaches
Runs indefinitely until manually stopped
%flink.ssql
INSERT INTO critical_alerts
SELECT patient_id, ward_id,
    CASE
        WHEN heart_rate < 50 OR heart_rate > 120 THEN 'HEART_RATE'
        WHEN spo2 < 92 THEN 'SPO2_LOW'
        WHEN systolic_bp > 160 OR systolic_bp < 85 THEN 'BP_CRITICAL'
        ELSE 'TEMP_ABNORMAL'
    END AS alert_type,
    CAST(heart_rate AS DOUBLE) AS alert_value,
    NOW() AS alert_time
FROM vitals_stream
WHERE heart_rate < 50 OR heart_rate > 120
   OR spo2 < 92
   OR systolic_bp > 160 OR systolic_bp < 85
   OR temperature > 39.5 OR temperature < 36.0;