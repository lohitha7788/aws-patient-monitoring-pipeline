import json, boto3, os
from datetime import datetime

sns = boto3.client('sns')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('PatientAlertHistory')
SNS_ARN = os.environ['SNS_TOPIC_ARN']

def lambda_handler(event, context):
    for record in event['Records']:
        payload = json.loads(record['kinesis']['data'])
        message = (
            f"CRITICAL ALERT\n"
            f"Patient: {payload['patient_id']}\n"
            f"Ward: {payload['ward_id']}\n"
            f"Alert Type: {payload['alert_type']}\n"
            f"Value: {payload['alert_value']}\n"
            f"Time: {payload['alert_time']}"
        )
        sns.publish(
            TopicArn=SNS_ARN,
            Message=message,
            Subject=f"Critical Alert - Ward {payload['ward_id']}"
        )
        table.put_item(Item={
            'alert_id': f"{payload['patient_id']}-{payload['alert_time']}",
            'patient_id': payload['patient_id'],
            'ward_id': payload['ward_id'],
            'alert_type': payload['alert_type'],
            'alert_value': str(payload['alert_value']),
            'alert_time': payload['alert_time'],
            'ttl': int(datetime.now().timestamp()) + (90 * 86400)
        })

    return {'statusCode': 200}
    }
