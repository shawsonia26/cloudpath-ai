# CloudPath AI Build Log

## October 4, 2026 — Lambda Security and Deployment Refactor

### Goal
Prepare the CloudPath AI Lambda backend for API Gateway while adding a
simple cost-protection mechanism for the private demo.

### Work Completed

- Added a private `DemoApiToken` CloudFormation parameter using `NoEcho`.
- Stored the local demo token in `.env.local`.
- Added `.env.local` and `.venv/` to `.gitignore`.
- Attempted to use Lambda reserved concurrency as an additional cost control.
- AWS rejected `ReservedConcurrentExecutions: 1` because it would reduce the
  account's unreserved concurrency below AWS's required minimum.
- Removed reserved concurrency rather than requesting a quota increase.

### Lambda Code Refactor

Originally, the Lambda Python code was embedded directly inside
`template.yaml`.

This became difficult to maintain because Python indentation was nested
inside YAML indentation.

The Lambda application code was therefore moved into:

`lambda/app.py`

The CloudFormation template now defines the AWS infrastructure separately
from the Python application logic.

### Local Python Environment

Created a Python virtual environment:

`.venv`

Installed `boto3` locally so VS Code/Pylance could resolve the AWS SDK.

Validated the Lambda Python syntax with:

`python3 -m py_compile lambda/app.py`

The compile test completed successfully.

### Lambda Packaging

Created a private S3 bucket for CloudFormation deployment artifacts.

Used:

`aws cloudformation package`

to package the local Lambda code and generate:

`infrastructure/packaged-template.yaml`

Validated the packaged CloudFormation template successfully.

### Deployment

Deployed the packaged template to the existing CloudFormation stack:

`cloudpath-ai-mvp`

Deployment completed successfully.

### Security Test

Two Lambda tests were performed.

#### Test 1 — Missing Token

Result:

`401 Unauthorized`

The request was rejected before Amazon Bedrock was invoked.

#### Test 2 — Valid Token

Result:

`200 OK`

Lambda successfully invoked Amazon Bedrock and Amazon Nova 2 Lite returned
an answer explaining Amazon S3.

### Architecture Verified

Valid Request:

Client
→ Lambda
→ Demo Token Validation
→ IAM
→ Amazon Bedrock Runtime
→ Amazon Nova 2 Lite
→ Lambda Response

Invalid Request:

Client
→ Lambda
→ Demo Token Validation
→ 401 Unauthorized
→ Bedrock is not invoked

### Important Lessons

1. CloudFormation template validation does not validate Python syntax embedded
   inside a YAML `ZipFile` block.

2. Separating application code from infrastructure code makes the project
   easier to test, maintain, and explain.

3. Lambda reserved concurrency depends on the account's available concurrency
   quota.

4. A `200` returned by the AWS Lambda Invoke API means Lambda was invoked
   successfully. The application itself may still return another status such
   as `401`.

5. Authentication should occur before invoking Bedrock so unauthorized
   requests do not generate model usage.

### Next Step

Create an Amazon API Gateway HTTP API with:

`POST /ask`

The API will route requests to the existing CloudPath AI Lambda function.

---

## November 2026 — API Gateway, Frontend Integration, and Production Validation

### API Gateway Integration

- Integrated an Amazon API Gateway HTTP API with the existing AWS Lambda backend.
- Configured the `POST /ask` endpoint.
- Verified that invalid demo tokens are rejected before Amazon Bedrock inference.
- Managed API Gateway integration and permissions through AWS CloudFormation.
- Applied API-level throttling as a basic request-control measure.

### Lovable Frontend

- Developed a responsive CloudPath AI interface using Lovable.
- Integrated TanStack Start server functions to communicate with the AWS API.
- Implemented a private demo access code and server-side API token handling.
- Added Preview Mode to display sample educational responses without AWS inference.
- Implemented rate limiting, input validation, timeout handling, and restricted redirect behavior.

### Production Troubleshooting

**Problem:** Live AWS requests succeeded in Lovable Preview but failed on the published website.

**Investigation:** The published Cloudflare Workers runtime did not support the original `redirect: "error"` configuration.

**Solution:** Updated the outbound request to use `redirect: "manual"` and reject unexpected redirects.

**Result:** Successfully tested Live AWS Mode on the published CloudPath AI website.

### Response Formatting

- Implemented Markdown rendering for AI-generated responses.
- Preserved existing security controls and backend functionality.
- Lovable reported 21 passing automated tests after the formatting update.
- Verified formatted responses through the application.

### Key Lessons

1. Development and production environments can behave differently.
2. Cloudflare Workers and Node.js may support different runtime features.
3. Sensitive API tokens should remain in server-side configuration.
4. API throttling and budget monitoring help manage usage but do not guarantee a hard spending limit.
5. Testing the complete application in production is essential.

### Current Status

CloudPath AI Version 1 is deployed and has successfully returned live Amazon Bedrock responses through the published frontend.

The next milestone is completing GitHub documentation and preparing the project for professional portfolio presentation.