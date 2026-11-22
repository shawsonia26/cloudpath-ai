"""CloudPath AI Lambda backend."""

import json
import os
import hmac
import boto3


bedrock = boto3.client("bedrock-runtime")

MODEL_ID = os.environ["BEDROCK_MODEL_ID"]
DEMO_API_TOKEN = os.environ["DEMO_API_TOKEN"]

SYSTEM_PROMPT = (
    "You are CloudPath AI, an AWS learning assistant. "
    "Explain AWS concepts accurately and clearly for learners preparing "
    "for the AWS Solutions Architect Associate exam. "
    "Be concise and practical. "
    "Use AWS terminology accurately. "
    "Clearly distinguish similar AWS services. "
    "Do not invent AWS features or behavior. "
    "If you are uncertain, say so rather than guessing."
)


def lambda_handler(event, _context):
    """Handle CloudPath AI requests and invoke Amazon Bedrock."""
    event = event or {}

    headers = event.get("headers") or {}

    provided_token = (
        headers.get("x-cloudpath-token")
        or headers.get("X-CloudPath-Token")
        or ""
    )

    if not hmac.compare_digest(provided_token, DEMO_API_TOKEN):
        return {
            "statusCode": 401,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "error": "Unauthorized"
            })
        }

    body = event.get("body")

    if isinstance(body, str):
        try:
            body = json.loads(body)
        except json.JSONDecodeError:
            body = {}

    if not isinstance(body, dict):
        body = {}

    question = body.get("question") or event.get(
        "question",
        "Explain the difference between a Security Group and a Network ACL."
    )

    response = bedrock.converse(
        modelId=MODEL_ID,
        system=[
            {
                "text": SYSTEM_PROMPT
            }
        ],
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "text": question
                    }
                ]
            }
        ],
        inferenceConfig={
            "maxTokens": 500,
            "temperature": 0.2
        }
    )

    answer = response["output"]["message"]["content"][0]["text"]

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps({
            "question": question,
            "answer": answer
        })
}