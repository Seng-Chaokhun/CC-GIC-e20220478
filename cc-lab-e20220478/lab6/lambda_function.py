
import os
import boto3
from urllib.parse import unquote_plus

s3 = boto3.client('s3')


def lambda_handler(event, context):
    # Get bucket name and decode the S3 object key
    s3_bucket = event['Records'][0]['s3']['bucket']['name']
    s3_key = unquote_plus(event['Records'][0]['s3']['object']['key'])

    # Skip files that are already organized
    if '/' in s3_key:
        return "File is already organized"

    # Get file extension
    file_type = os.path.splitext(s3_key)[1][1:].lower()

    if not file_type:
        return "File has no extension"

    # Move file into its corresponding folder
    new_s3_key = file_type + '/' + os.path.basename(s3_key)

    s3.copy_object(
        Bucket=s3_bucket,
        CopySource={
            'Bucket': s3_bucket,
            'Key': s3_key
        },
        Key=new_s3_key
    )

    s3.delete_object(
        Bucket=s3_bucket,
        Key=s3_key
    )

    # Count files in each folder
    folder_names = []
    response = s3.list_objects_v2(Bucket=s3_bucket)

    for obj in response.get('Contents', []):
        if obj['Key'].endswith('/'):
            continue

        folder_name = obj['Key'].split('/')[0]

        if folder_name not in [f[0] for f in folder_names]:
            result = s3.list_objects_v2(
                Bucket=s3_bucket,
                Prefix=folder_name + '/'
            )

            num_files = sum(
                1 for item in result.get('Contents', [])
                if not item['Key'].endswith('/')
            )

            folder_names.append((folder_name, num_files))

    # Print file counts
    for folder in folder_names:
        print('We have {} {} file(s).'.format(
            folder[1], folder[0]
        ))

    return folder_names
