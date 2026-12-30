# Serverless REST API on AWS (API Gateway + Lambda + DynamoDB)

A fully serverless CRUD REST API built on AWS using **Amazon API Gateway**, **AWS Lambda (Python 3.12)**, **AWS IAM**, and **Amazon DynamoDB** with On-Demand (pay-per-request) capacity.

## Architecture Diagram

![AWS Serverless REST API Architecture](images/architecture-diagram.png)

## AWS Services Used
| Service | Resource Name | Purpose |
| :--- | :--- | :--- |
| **Amazon API Gateway** | `users-api` (`/users`, stage: `dev`) | Exposes HTTPS endpoints (`POST`, `GET`, `PUT`, `DELETE`) with CORS & Lambda Proxy Integration |
| **AWS Lambda** | `users-api-handler` (Python 3.12) | Routes HTTP methods and performs CRUD operations via `boto3` |
| **Amazon DynamoDB** | `users` (Partition Key: `id` String) | Serverless NoSQL storage in On-Demand capacity mode |
| **AWS IAM** | `lambda-users-api-role` | Grants Lambda CloudWatch logging & DynamoDB access |

## API Endpoints
Base URL: `https://<api-id>.execute-api.<region>.amazonaws.com/dev`

| Method | Endpoint | Action |
| :--- | :--- | :--- |
| `POST` | `/users` | Create a new user (`{"id":"123","name":"Alice","info":"Tester"}`) |
| `GET` | `/users?id=123` | Fetch a user by `id` |
| `PUT` | `/users` | Update a user's `info` field (`{"id":"123","info":"Updated info"}`) |
| `DELETE` | `/users?id=123` | Delete a user by `id` |

## Testing (PowerShell)
```powershell
$base = "https://<api-id>.execute-api.<region>[.amazonaws.com/dev](https://.amazonaws.com/dev)"

# CREATE (POST)
$body = @{ id = "123"; name = "Alice"; info = "Tester" } | ConvertTo-Json
Invoke-RestMethod -Uri "$base/users" -Method Post -ContentType "application/json" -Body $body

# READ (GET)
Invoke-RestMethod -Uri "$base/users?id=123" -Method Get

# UPDATE (PUT)
$body = @{ id = "123"; info = "Updated info" } | ConvertTo-Json
Invoke-RestMethod -Uri "$base/users" -Method Put -ContentType "application/json" -Body $body

# DELETE
Invoke-RestMethod -Uri "$base/users?id=123" -Method Delete
