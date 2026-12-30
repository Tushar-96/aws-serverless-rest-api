import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('users')

def lambda_handler(event, context):
    method = event['httpMethod']

    if method == 'POST':
        body = json.loads(event['body'])
        table.put_item(Item=body)
        return {
            'statusCode': 200,
            'body': json.dumps('User created')
        }

    elif method == 'GET':
        user_id = event['queryStringParameters']['id']
        response = table.get_item(Key={'id': user_id})
        item = response.get('Item', {})
        return {
            'statusCode': 200,
            'body': json.dumps(item)
        }

    elif method == 'PUT':
        body = json.loads(event['body'])
        user_id = body['id']
        table.update_item(
            Key={'id': user_id},
            UpdateExpression="set info=:i",
            ExpressionAttributeValues={':i': body['info']}
        )
        return {
            'statusCode': 200,
            'body': json.dumps('User updated')
        }

    elif method == 'DELETE':
        user_id = event['queryStringParameters']['id']
        table.delete_item(Key={'id': user_id})
        return {
            'statusCode': 200,
            'body': json.dumps('User deleted')
        }

    else:
        return {
            'statusCode': 400,
            'body': json.dumps('Unsupported method')
        }
