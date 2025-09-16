# calculations/temporal/worker.py
import asyncio
import os
import django
from temporalio.client import Client
from temporalio.worker import Worker

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from pipeline_runner.temporal.hard_calculations.workflows import RunCalculationWorkflow, RunMultiplicationWorkflow
from pipeline_runner.temporal.hard_calculations.activities import perform_calculation, perform_multiplication
from pipeline_runner.temporal.scheduled_tasks.workflows import CronWorkflow
from pipeline_runner.temporal.scheduled_tasks.activities import heartbeat
import logging

async def main():
    logging.basicConfig(level=logging.INFO)
    temporal_host = os.getenv("TEMPORAL_HOST", "localhost")
    client = await Client.connect(f"{temporal_host}:7233")
    worker = Worker(
        client,
        task_queue="calc-task-queue",
        workflows=[RunCalculationWorkflow, RunMultiplicationWorkflow, CronWorkflow],
        activities=[perform_calculation, perform_multiplication, heartbeat],
    )
    await worker.run()

if __name__ == "__main__":
    asyncio.run(main())
