import asyncio
from datetime import timedelta
from temporalio.client import (
    Client,
    Schedule,
    ScheduleActionStartWorkflow,
    ScheduleSpec,
    ScheduleIntervalSpec,
    ScheduleState,
)
from pipeline_runner.temporal.scheduled_tasks.workflows import CronWorkflow
import os

async def main():
    client = await Client.connect(os.getenv("TEMPORAL_HOST", "localhost") + ":7233")

    await client.create_schedule(
        "heartbeat-schedule",
        Schedule(
            action=ScheduleActionStartWorkflow(
                CronWorkflow.run,
                id="heartbeat-cron-workflow",
                task_queue="calc-task-queue",
            ),
            spec=ScheduleSpec(
                intervals=[ScheduleIntervalSpec(every=timedelta(seconds=10))]
            ),
            state=ScheduleState(note="Scheduled heartbeat task."),
        ),
    )
    print("Scheduled heartbeat workflow.")

if __name__ == "__main__":
    asyncio.run(main())
