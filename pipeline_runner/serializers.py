from rest_framework import serializers
from .models import CalculationResult

class CalculationResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = CalculationResult
        fields = "__all__"
