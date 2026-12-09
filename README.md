# CloudPath AI ☁️

### Serverless Generative AI Learning Assistant Built on AWS

CloudPath AI is a serverless generative AI application designed to help learners understand AWS services, cloud architecture, and technical troubleshooting scenarios.

The application combines AWS cloud infrastructure with Amazon Bedrock to provide AI-generated explanations. It also introduces a structured approach to architectural decision-making called **HAS → NEEDS → DECIDER → SERVICE**.

**Project status:** MVP successfully deployed and tested in a live AWS environment as an independent portfolio project.

**Live application:** https://cloudpathai.lovable.app/

*Live AWS Mode is privately restricted. Public visitors may not have access to the application or its live AI features.*

## Project Objectives

- Build a practical generative AI application using AWS services.
- Gain hands-on experience with serverless architecture.
- Deploy cloud infrastructure using Infrastructure as Code (IaC).
- Apply IAM access control and API protection principles.
- Implement basic cost-conscious controls.
- Practice troubleshooting across development and production environments.

## Architecture

![CloudPath AI AWS Architecture](architecture/cloudpath-architecture.png)

**Request flow:**

User → Lovable Frontend → TanStack Start Server Function → Amazon API Gateway → AWS Lambda → Amazon Bedrock (Nova 2 Lite)

The generated response travels back through the same application components to the user.

**AWS Region:** us-east-1

### Core Technologies

| Technology | Purpose |
|---|---|
| Lovable | Frontend development and deployment |
| TanStack Start | Server-side application functions |
| Amazon API Gateway | HTTP API endpoint |
| AWS Lambda | Serverless backend processing |
| Amazon Bedrock | Generative AI inference |
| Amazon Nova 2 Lite | Foundation model |
| AWS IAM | Lambda execution role and Bedrock access permissions |
| AWS CloudFormation | Infrastructure provisioning |
| Amazon CloudWatch | Lambda logging and monitoring |
| Amazon S3 | Deployment artifact storage |
| Python | Lambda application logic |
| Git/GitHub | Version control and documentation |

## How CloudPath AI Works

1. A user enters an AWS-related question in the frontend.
2. The application validates the question.
3. In private Live Mode, a server-side function verifies access and sends an authenticated HTTPS request to API Gateway.
4. API Gateway invokes an AWS Lambda function.
5. Lambda validates the demo API token and uses Amazon Bedrock to generate a response.
6. The response returns through the API and appears in the application.

The frontend also includes a **Preview Mode** that displays sample educational responses without invoking AWS.

## Architecture Reasoning Framework

CloudPath AI introduces a four-step approach to evaluating cloud architecture scenarios:

**HAS → NEEDS → DECIDER → SERVICE**

- **HAS:** Identify the existing infrastructure and technical environment.
- **NEEDS:** Determine the business and technical requirements.
- **DECIDER:** Identify the constraint or requirement that determines the appropriate architecture.
- **SERVICE:** Select the AWS service that meets those requirements.

### Example

**Scenario:** An EC2 instance in a private subnet needs access to Amazon S3 without using the public internet.

**HAS:** EC2 instance in a private subnet.

**NEEDS:** Private connectivity to Amazon S3.

**DECIDER:** Avoid internet-based access while connecting to S3.

**SERVICE:** Amazon S3 Gateway VPC Endpoint.

This framework supports structured technical reasoning rather than memorizing isolated AWS service definitions.

## Security Considerations

CloudPath AI includes multiple protections:

- Private demo access code validated on the server.
- Application-specific demo API token stored in server-side environment secrets.
- Lambda-side token validation before invoking Amazon Bedrock.
- IAM execution role with restricted service actions and further model-level permission restrictions planned.
- HTTPS communication.
- Input validation and request rate limiting.
- Restricted redirect handling to prevent unexpected forwarding of sensitive headers.
- Error messages designed not to expose credentials.
- No intentional logging of tokens, passcodes, or authorization headers.

**Security scope:** These safeguards support a controlled portfolio demonstration. The application does not claim to provide enterprise-grade authentication or an unrestricted public AI service.

## Cost-Conscious Design

The MVP uses managed serverless components rather than continuously running application servers.

Cost-conscious practices include:

- Preview Mode without AWS inference requests.
- Private access to Live Mode.
- Application-level request limiting.
- API Gateway throttling.
- Serverless infrastructure.
- AWS budget monitoring.

**Important:** Throttling and budget alerts are not guaranteed spending limits. AWS services may still incur charges.

## Challenges and Troubleshooting

### CloudFormation and Lambda Deployment

**Challenge:** Initial infrastructure deployment failures and Python indentation errors.

**Resolution:** Moved the Lambda application into a separate Python file, performed local syntax validation, packaged deployment artifacts, and redeployed using CloudFormation.

### Lambda Concurrency Configuration

**Challenge:** A reserved-concurrency setting conflicted with account-level unreserved concurrency requirements.

**Resolution:** Removed the incompatible configuration and used supported application and API-level request controls.

### Infrastructure Consistency

**Challenge:** The local CloudFormation template did not initially include all deployed API Gateway resources.

**Resolution:** Reconciled the local infrastructure template with the deployed stack and validated the CloudFormation update.

### Production Runtime Compatibility

**Challenge:** AWS requests succeeded in Lovable Preview but failed after publishing the application.

**Investigation:** The published Cloudflare Workers runtime did not support the configured redirect handling.

**Resolution:** Updated the outbound request to use manual redirect handling, explicitly rejected unexpected redirects, and improved safe error handling.

**Result:** The published application successfully returned an Amazon Bedrock-generated response.

## Testing and Validation

Testing included:

- Successful AWS Lambda/API integration.
- Rejection of unauthorized API requests.
- Correct and incorrect demo passcode scenarios.
- Input and response validation.
- Redirect protection.
- Production end-to-end testing.
- Automated application tests.

**Latest reported frontend application test result (December 9, 2026):** 21 of 21 automated tests passed across three test files, according to Lovable's technical assessment.

Test coverage includes input validation, demo access protection, rate limiting, request timeouts, redirect protection, credential exposure safeguards, Markdown rendering, and Preview Mode isolation.

### Successful Live AWS Response

The following screenshot demonstrates CloudPath AI successfully
returning an Amazon Bedrock response through the deployed AWS backend.

![CloudPath AI Live AWS Response](screenshots/2026-11-08-cloudpath-ai-live-aws-response.png)


## Project Results

CloudPath AI demonstrates practical experience with:

- Serverless AWS architecture.
- Generative AI integration.
- Infrastructure as Code.
- API development and integration.
- IAM security fundamentals.
- Troubleshooting deployment and runtime issues.
- Technical documentation.
- Cost-conscious application design.

## Future Improvements

Potential enhancements include:

- More consistent response formatting.
- Improved architectural reasoning explanations.
- AWS documentation references for technical accuracy.
- Expanded testing and observability.
- A refined portfolio demonstration.

## Author

**Sonia Shaw**

- Bachelor of Technology in Computer Systems — Magna Cum Laude
- AWS Certified Solutions Architect – Associate
- AWS Certified Cloud Practitioner
- Certified ScrumMaster (CSM)

LinkedIn: https://www.linkedin.com/in/sonia-shaw-tech/

Portfolio: https://soniashaw.com

*CloudPath AI is an independently developed portfolio project and is not an official AWS product.*