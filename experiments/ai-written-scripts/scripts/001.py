# packages: boto3 moto
# task: upload, list and presign files in S3
import boto3
from moto import mock_aws


@mock_aws
def main():
    s3 = boto3.client("s3", region_name="us-east-1")
    bucket = "demo-bucket"
    s3.create_bucket(Bucket=bucket)

    for i in range(3):
        s3.put_object(Bucket=bucket, Key=f"reports/r{i}.txt", Body=f"report {i}".encode())

    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=bucket, Prefix="reports/"):
        for obj in page.get("Contents", []):
            print(obj["Key"], obj["Size"])

    body = s3.get_object(Bucket=bucket, Key="reports/r1.txt")["Body"].read()
    print("content:", body.decode())

    url = s3.generate_presigned_url(
        "get_object", Params={"Bucket": bucket, "Key": "reports/r1.txt"}, ExpiresIn=3600
    )
    print("presigned:", url)


if __name__ == "__main__":
    main()
