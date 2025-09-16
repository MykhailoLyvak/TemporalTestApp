from asgiref.sync import sync_to_async
from temporalio import activity
from pipeline_runner.models import CalculationResult
from pipeline_runner.temporal.hard_calculations.schemas import CalculateTwoNumbers

@activity.defn
async def perform_calculation(data: CalculateTwoNumbers) -> int:
    result = data.x + data.y
    await sync_to_async(CalculationResult.objects.create)(x=data.x, y=data.y, result=result)
    return result

@activity.defn
async def perform_multiplication(data: CalculateTwoNumbers) -> int:
    result = data.x * data.y
    await sync_to_async(CalculationResult.objects.create)(x=data.x, y=data.y, result=result)
    return result
