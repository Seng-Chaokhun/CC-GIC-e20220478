# Cloud Computing Midterm Practical — Variant 9

## Student Information
- Name: Seng Chaokhun
- Student ID: e20220478
- Class Group: C

## AWS Configuration
- Region: us-east-1
- VPC: data-vpc
- CIDR: 10.83.0.0/24
- Public Subnet A: 10.83.0.0/26
- Public Subnet B: 10.83.0.64/26
- EC2: ddb-client
- IAM Role: LabRole

## DynamoDB Configuration
- Table: enrollments
- Partition Key: student_id (String)
- Sort Key: course_code (String)
- GSI: course-index
- GSI Partition Key: course_code (String)
- Projection: ALL

## Results
- Batch write: 6 items
- Student query: 3 enrollments
- Course prefix query: 1 enrollment
- GSI query for GIC-CC: 3 enrollments
- Duplicate write: ConditionalCheckFailedException
- Safe update: score changed from 78 to 83
- Final item count: 6

## Explanation
The base table cannot efficiently query all students enrolled in GIC-CC because its partition key is student_id. The course-index GSI allows querying directly by course_code.
