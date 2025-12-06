'''
code Lambda function to invoke Mistral model via Bedrock
'''

import boto3
import json

bedrock = boto3.client(
    service_name='bedrock-runtime',
    region_name='eu-north-1'
)

modelId = "arn:aws:bedrock:eu-north-1:278626298768:inference-profile/eu.mistral.pixtral-large-2502-v1:0"


def lambda_handler(event, context):
    print("Event:", json.dumps(event))

    requestBody = json.loads(event["body"])
    prompt = requestBody["prompt"]

    # CORRECT FORMAT FOR MISTRAL
    body = {
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_tokens": 400,
        "temperature": 0.75
    }

    # INVOCATION
    bedrockResponse = bedrock.invoke_model(
        modelId=modelId,
        body=json.dumps(body),
        accept="application/json",
        contentType="application/json"
    )

    # READ RESPONSE
    response_body = json.loads(bedrockResponse["body"].read())
    #print(json.dumps(response_body, indent=2))
    # Extract Mistral text safely
    response_text = response_body["choices"][0]["message"]["content"]

    

    apiResponse = {
        "statusCode": 200,
        "body": json.dumps({
            "prompt": prompt,
            "response": response_text
        })
    }

    return apiResponse
