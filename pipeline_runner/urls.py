from django.urls import path
from .views import CalculationView, MultiplicationView, WorkflowStatusView

urlpatterns = [
    path("calculate/", CalculationView.as_view()),
    path("multiply/", MultiplicationView.as_view()),
    path("status/<str:workflow_id>/", WorkflowStatusView.as_view()),
]

app_name = "pipeline_runner"