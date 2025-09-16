from datetime import timedelta
from temporalio import workflow

with workflow.unsafe.imports_passed_through():
    from ..scheduled_tasks.activities import heartbeat

@workflow.defn
class CronWorkflow:
    @workflow.run
    async def run(self) -> None:
        await workflow.execute_activity(
            heartbeat,
            "Cron Workflow",
            schedule_to_close_timeout=timedelta(seconds=15),
        )
