# Cloud Lab 6 — Processing Amazon S3 Events Using AWS Lambda

## 1. Lab Information

- **Student Name:** Seng Chaokhun
- **Student ID:** e20220478
- **Class Group:** C
- **AWS Region:** us-east-1
- **S3 Bucket:** my-bucket-469766433716
- **Lambda Function:** educative-lambda-function
- **Runtime:** Python 3.12
- **Execution Role:** LabRole

## 2. Objectives

- Create an Amazon S3 bucket.
- Create an AWS Lambda function.
- Configure an S3 PUT event trigger.
- Automatically organize uploaded files by file extension.
- Monitor Lambda execution using Amazon CloudWatch Logs.

## 3. Implementation

An S3 event notification triggers the Lambda function whenever an object is uploaded to the bucket.

The Python function uses Boto3 to:

1. Retrieve the S3 bucket name and object key from the event.
2. Decode the object key to handle spaces and special characters.
3. Identify the file extension.
4. Copy the file into a folder matching its extension.
5. Delete the original object from the bucket root.
6. Count files in each folder and print the results to CloudWatch Logs.

## 4. Testing and Results

The following file types were tested successfully:

| File type | Destination |
| --------- | ----------- |
| TXT       | `txt/`      |
| PNG       | `png/`      |
| PDF       | `pdf/`      |

The Lambda function automatically organized the uploaded files into their corresponding folders.

CloudWatch Logs confirmed successful execution and displayed file counts, including:

- `We have 1 pdf file(s).`
- `We have 1 png file(s).`
- `We have 2 txt file(s).`

## 5. Conclusion

This lab demonstrated event-driven file processing using Amazon S3 and AWS Lambda. The S3 PUT event trigger automatically invokes the Lambda function when a file is uploaded. The function organizes files by extension and reports the file counts through Amazon CloudWatch Logs.

The implementation was tested successfully using PDF, PNG, and TXT files.
