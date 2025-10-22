import json
import boto3
import base64
import os

dynamodb = boto3.client('dynamodb')
s3 = boto3.client('s3')

TABLE = os.environ['STUDENTS_TABLE']
BUCKET = os.environ['PHOTOS_BUCKET']

def lambda_handler(event, context):
    try:
        # Handle Lambda proxy and non-proxy integrations
        if 'body' in event and event['body']:
            body = json.loads(event['body'])
        else:
            body = event  # non-proxy integration sends JSON directly

        student_id = body['StudentID']
        name = body['Name']
        address = body['Address']
        email = body['Email']
        phone = body['Phone']
        photo_filename = body['PhotoFilename']
        photo_base64 = body['PhotoBase64']

        # Upload photo to S3
        s3.put_object(
            Bucket=BUCKET,
            Key=photo_filename,
            Body=base64.b64decode(photo_base64),
            ContentType='image/jpeg'
        )

        # Store data in DynamoDB
        dynamodb.put_item(
            TableName=TABLE,
            Item={
                'StudentID': {'S': student_id},
                'Name': {'S': name},
                'Address': {'S': address},
                'Email': {'S': email},
                'Phone': {'S': phone},
                'PhotoFilename': {'S': photo_filename}
            }
        )

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'message': 'created', 'StudentID': student_id})
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'message': 'Internal error', 'detail': str(e)})
        }
