import json, time, random, boto3
from datetime import datetime, timezone

# Replace with your actual IoT endpoint
IOT_ENDPOINT = "a2lbsldkkmhzop-ats.iot.ca-central-1.amazonaws.com"
client = boto3.client('iot-data',
    endpoint_url=f"https://{IOT_ENDPOINT}")



WARDS = [f'W{i}' for i in range(1, 13)]
PATIENTS = [f'P{i:03d}' for i in range(1, 51)]

def generate_vitals(patient_id, ward_id):
   now = datetime.now(timezone.utc)
   return {
       'patient_id': patient_id,
       'ward_id': ward_id,
       'heart_rate': random.randint(45, 130),
       'spo2': round(random.uniform(88, 100), 1),
       'systolic_bp': random.randint(80, 180),
       'diastolic_bp': random.randint(50, 110),
       'temperature': round(random.uniform(35.5, 40.5), 1),
       'timestamp': now.strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z',
       'epoch_ms': int(now.timestamp() * 1000),
       'device_id': f'DEV-{patient_id}'
   }

while True:
   for i, patient in enumerate(PATIENTS):
       ward = WARDS[i % 12]
       payload = generate_vitals(patient, ward)
       try:
           client.publish(
               topic=f'hospital/vitals/{ward}',
               qos=1,
               payload=json.dumps(payload))
           print(f"Published: {patient} → {ward} | HR:{payload['heart_rate']} SpO2:{payload['spo2']} @ {payload['timestamp']}")
       except Exception as e:
           print(f"Publish error for {patient}: {e}")
   time.sleep(5)