from django.db import models

class CalculationResult(models.Model):
    x = models.IntegerField()
    y = models.IntegerField()
    result = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
