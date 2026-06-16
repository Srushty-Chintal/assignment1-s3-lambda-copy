import boto3
import os
import urllib.parse

s3_client = boto3.client("s3")

DESTINATION_BUCKET = os.environ["DESTINATION_BUCKET"]


def lambda_handler(event, context):
    try:
        for record in event["Records"]:
            source_bucket = record["s3"]["bucket"]["name"]
            object_key = urllib.parse.unquote_plus(
                record["s3"]["object"]["key"]
            )

            copy_source = {
                "Bucket": source_bucket,
                "Key": object_key
            }

            s3_client.copy_object(
                CopySource=copy_source,
                Bucket=DESTINATION_BUCKET,
                Key=object_key
            )

            print(
                f"Copied {object_key} from {source_bucket} "
                f"to {DESTINATION_BUCKET}"
            )

        return {
            "statusCode": 200,
            "body": "File copied successfully"
        }

    except Exception as error:
        print(f"Error: {str(error)}")
        raise error