Critical vitals in last hour:
SELECT patient_id, ward_id, heart_rate, spo2, temperature, timestamp
FROM vitals_db.vitals_enriched
WHERE heart_rate > 120 
   OR spo2 < 92
   OR systolic_bp > 160
   OR temperature > 39.5
ORDER BY timestamp DESC
LIMIT 100;

Ward-level average vitals:
SELECT ward_id,
       AVG(heart_rate) AS avg_hr,
       AVG(spo2) AS avg_spo2,
       AVG(temperature) AS avg_temp
FROM vitals_db.vitals_enriched
GROUP BY ward_id
ORDER BY ward_id;

Alert frequency per ward:
SELECT ward_id, COUNT(*) AS alert_count
FROM vitals_db.vitals_enriched
WHERE heart_rate > 120 
   OR spo2 < 92
   OR systolic_bp > 160
   OR temperature > 39.5
GROUP BY ward_id
ORDER BY alert_count DESC;

Rolling average trend for a patient:
SELECT patient_id, timestamp, 
       rolling_avg_hr, 
       rolling_avg_spo2,
       rolling_avg_temp
FROM vitals_db.vitals_enriched
WHERE patient_id = 'P001'
ORDER BY timestamp;

Diagnosis summary with alert count:
SELECT diagnosis,
       COUNT(*) AS total_records,
       SUM(CASE WHEN heart_rate > 120 OR spo2 < 92 
                OR systolic_bp > 160 OR temperature > 39.5 
                THEN 1 ELSE 0 END) AS alert_count,
       ROUND(AVG(heart_rate), 1) AS avg_hr,
       ROUND(AVG(spo2), 1) AS avg_spo2
FROM vitals_db.vitals_enriched
GROUP BY diagnosis
ORDER BY alert_count DESC;