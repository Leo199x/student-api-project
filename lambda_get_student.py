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
        # Get student ID from path parameter
        student_id = event['pathParameters']['id']

        if not student_id:
            raise ValueError("StudentID not provided")

        # Fetch from DynamoDB
        response = dynamodb.get_item(
            TableName=TABLE,
            Key={'StudentID': {'S': student_id}}
        )

        if 'Item' not in response:
            return {
                'statusCode': 404,
                'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
                'body': json.dumps({'message': 'Student not found'})
            }

        item = response['Item']

        # Fetch photo
        photo_filename = item['PhotoFilename']['S']
        photo_obj = s3.get_object(Bucket=BUCKET, Key=photo_filename)
        photo_base64 = base64.b64encode(photo_obj['Body'].read()).decode('utf-8')

        result = {
            'StudentID': item['StudentID']['S'],
            'Name': item['Name']['S'],
            'Address': item['Address']['S'],
            'Email': item['Email']['S'],
            'Phone': item['Phone']['S'],
            'PhotoFilename': photo_filename,
            'PhotoBase64': photo_base64
        }

        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
            'body': json.dumps(result)
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'message': 'Internal error', 'detail': str(e)})
        }
