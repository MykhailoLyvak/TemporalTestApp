import os
from asgiref.sync import async_to_sync
from rest_framework.views import APIView
from rest_framework.response import Response
from temporalio.client import Client
from .temporal.hard_calculations.workflows import RunCalculationWorkflow, RunMultiplicationWorkflow


class CalculationView(APIView):
    def post(self, request):
        x = int(request.data.get("x"))
        y = int(request.data.get("y"))

        async def _start_workflow():
            temporal_host = os.getenv("TEMPORAL_HOST", "localhost")
            client = await Client.connect(f"{temporal_host}:7233")
            handle = await client.start_workflow(
                RunCalculationWorkflow.run,
                args=(x, y),
                id=f"calc-{x}-{y}",
                task_queue="calc-task-queue",
            )
            return handle.id

        workflow_id = async_to_sync(_start_workflow)()
        return Response({"workflow_id": workflow_id})


class MultiplicationView(APIView):
    def post(self, request):
        x = int(request.data.get("x"))
        y = int(request.data.get("y"))

        async def _start_workflow():
            temporal_host = os.getenv("TEMPORAL_HOST", "localhost")
            client = await Client.connect(f"{temporal_host}:7233")
            handle = await client.start_workflow(
                RunMultiplicationWorkflow.run,
                args=(x, y),
                id=f"mult-{x}-{y}",
                task_queue="calc-task-queue",
            )
            return handle.id

        workflow_id = async_to_sync(_start_workflow)()
        return Response({"workflow_id": workflow_id})


class WorkflowStatusView(APIView):
    def get(self, request, workflow_id):
        async def _get_result():
            temporal_host = os.getenv("TEMPORAL_HOST", "localhost")
            client = await Client.connect(f"{temporal_host}:7233")
            handle = client.get_workflow_handle(workflow_id)
            result = await handle.result()
            return result

        result = async_to_sync(_get_result)()
        return Response({"workflow_id": workflow_id, "result": result})
