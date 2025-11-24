#!/usr/bin/env python3

import aws_cdk as cdk
from aws_cdk import (
    CfnOutput,
    Stack,
    aws_ec2 as ec2,
    aws_ecs as ecs,
    aws_ecr_assets as ecr_assets,
    aws_rds as rds,
    aws_elasticloadbalancingv2 as elbv2,
    aws_logs as logs,
)
from constructs import Construct


class Nova1Stack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # VPC
        vpc = ec2.Vpc(self, "Vpc", max_azs=2, nat_gateways=0)

        # RDS PostgreSQL
        db = rds.DatabaseInstance(
            self,
            "Database",
            engine=rds.DatabaseInstanceEngine.postgres(
                version=rds.PostgresEngineVersion.VER_15
            ),
            instance_type=ec2.InstanceType.of(
                ec2.InstanceClass.BURSTABLE3, ec2.InstanceSize.MICRO
            ),
            vpc=vpc,
            vpc_subnets=ec2.SubnetSelection(
                subnet_type=ec2.SubnetType.PUBLIC
            ),
            credentials=rds.Credentials.from_generated_secret("novauser"),
            database_name="novadb",
            publicly_accessible=False,
        )

        # ECS Cluster
        cluster = ecs.Cluster(self, "Cluster", vpc=vpc)

        # Task Definition
        task_def = ecs.FargateTaskDefinition(
            self, "TaskDef", cpu=256, memory_limit_mib=512
        )

        # Docker Image
        image = ecr_assets.DockerImageAsset(self, "Image", directory="..", exclude=["cdk/**", "venv/**", ".git/**"], platform=ecr_assets.Platform.LINUX_AMD64)

        # Container
        container = task_def.add_container(
            "Container",
            image=ecs.ContainerImage.from_docker_image_asset(image),
            environment={
                "DB_HOST": db.db_instance_endpoint_address,
                "DB_PORT": str(db.db_instance_endpoint_port),
                "POSTGRES_USER": "novauser",
                "POSTGRES_PASSWORD": db.secret.secret_value_from_json("password").to_string(),
                "POSTGRES_DB": "novadb",
                "DEBUG": "False",
            },
            logging=ecs.LogDriver.aws_logs(stream_prefix="nova1"),
        )
        container.add_port_mappings(ecs.PortMapping(container_port=8000))

        # Security Group for Fargate Service
        sg = ec2.SecurityGroup(self, "ServiceSG", vpc=vpc)

        # Fargate Service
        service = ecs.FargateService(
            self,
            "Service",
            cluster=cluster,
            task_definition=task_def,
            security_groups=[sg],
            assign_public_ip=True,
        )

        # Application Load Balancer
        lb = elbv2.ApplicationLoadBalancer(
            self, "LB", vpc=vpc, internet_facing=True
        )
        listener = lb.add_listener("Listener", port=80)
        listener.add_targets(
            "Target", 
            port=8000, 
            targets=[service],
            health_check=elbv2.HealthCheck(path="/api/v1/health")
        )

        # Outputs
        CfnOutput(self, "LoadBalancerDNS", value=lb.load_balancer_dns_name)


app = cdk.App()
Nova1Stack(app, "Nova1Stack")

app.synth()
