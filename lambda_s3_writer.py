import json, boto3, base64, os
from datetime import datetime

s3 = boto3.client('s3')
BUCKET = os.environ['BUCKET_NAME']

def lambda_handler(event, context):
    for record in event['Records']:
        data = json.loads(base64.b64decode(record['kinesis']['data']))

        ward = data.get('ward_id', 'UNKNOWN')
        now = datetime.utcnow()

        key = (
            f"raw/vitals/ward={ward}/"
            f"year={now.year}/month={now.month:02d}/"
            f"day={now.day:02d}/hour={now.hour:02d}/"
            f"{data.get('patient_id','unknown')}-{now.isoformat()}.json"
        )

        s3.put_object(
            Bucket=BUCKET,
            Key=key,
            Body=json.dumps(data),
            ContentType='application/json'
        )

    return {'statusCode': 200}