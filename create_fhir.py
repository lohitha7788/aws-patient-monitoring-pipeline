import json

wards = [f'W{i}' for i in range(1, 13)]
diagnoses = ['Hypertension', 'Diabetes', 'COPD', 'Heart Failure', 
             'Pneumonia', 'Arrhythmia', 'Sepsis', 'Asthma']

records = []
for i in range(1, 51):
    patient_id = f'P{i:03d}'
    ward_id = wards[(i-1) % 12]
    diagnosis = diagnoses[(i-1) % len(diagnoses)]
    records.append({
        'patient_id': patient_id,
        'ward_id': ward_id,
        'admission_date': '2026-06-01',
        'diagnosis': diagnosis
    })

with open('patients_full.json', 'w') as f:
    for r in records:
        f.write(json.dumps(r) + '\n')

print('Done')