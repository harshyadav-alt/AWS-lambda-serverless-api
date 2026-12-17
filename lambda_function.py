
import json

def lambda_handler(event, context):
    response = {
        "project": "AWS Lambda & Serverless",
        "student": "Harsh Yadav",
        "message": "Hello! Your Serverless API is working successfully.",
        "status": "Success"
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(response)
    }
