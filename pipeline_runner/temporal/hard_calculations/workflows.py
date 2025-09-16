from datetime import timedelta
from temporalio import workflow
from pipeline_runner.temporal.hard_calculations.schemas import CalculateTwoNumbers

@workflow.defn
class RunCalculationWorkflow:
    @workflow.run
    async def run(self, x: int, y: int) -> int:
        result = await workflow.execute_activity(
            "perform_calculation",
            args=[CalculateTwoNumbers(x=x, y=y)],
            schedule_to_close_timeout=timedelta(seconds=10),
        )
        return result

@workflow.defn
class RunMultiplicationWorkflow:
    @workflow.run
    async def run(self, x: int, y: int) -> int:
        result = await workflow.execute_activity(
            "perform_multiplication",
            args=[CalculateTwoNumbers(x=x, y=y)],
            schedule_to_close_timeout=timedelta(seconds=10),
        )
        return result
