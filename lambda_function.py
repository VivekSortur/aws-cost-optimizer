import boto3

def lambda_handler(event, context):
    ec2 = boto3.client('ec2')
    
    # Find only EC2 instances with tag Env=Dev
    response = ec2.describe_instances(
        Filters=[
            {'Name': 'tag:Env', 'Values': ['Dev']},
            {'Name': 'instance-state-name', 'Values': ['running']}
        ]
    )
    
    ids = []
    for r in response['Reservations']:
        for inst in r['Instances']:
            ids.append(inst['InstanceId'])
    
    if ids:
        ec2.stop_instances(InstanceIds=ids)
        print(f"Stopped instances: {ids}")
        return f"Cost Saved! Stopped {len(ids)} instances: {ids}"
    else:
        print("No running Dev instances found")
        return "No running Dev instances found - No cost to save"
