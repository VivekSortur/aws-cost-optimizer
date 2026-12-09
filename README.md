# AWS Cost Optimizer - Auto Stop EC2

Dev EC2 instances were left running overnight, increasing AWS costs unnecessarily. I built an automated system to stop them daily.

## What It Does
Automatically stops all Dev EC2 instances every day at 8:00 PM IST to save cost.

## Architecture
EventBridge Scheduler -> Lambda -> EC2 Stop API
![Architecture](architecture.jpg)

- **EventBridge Scheduler:** `stop-dev-daily` - Triggers daily at 8:00 PM
- **Lambda:** `cost-optimizer-stop-ec2` - Stops the EC2 instances
- **EC2:** Only stops instances with Tag `Env=Dev`

## How It Works
1. EventBridge triggers Lambda daily at 8:00 PM
2. Lambda finds EC2 instances with Tag `Env=Dev` and state `running` using `describe_instances`
3. If found, it stops them using `stop_instances`
4. If no running instances are found, it returns "No running Dev instances found"

## Tech Used
- AWS Lambda (Python + Boto3)
- Amazon EventBridge Scheduler
- Amazon EC2
- IAM Role (EC2 Stop Permission)

## Future Improvements
- Add Auto-Start at 9:00 AM
- Add SNS Email Alert when EC2 is stopped

**Author:** VivekSortur
