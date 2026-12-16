from django.db import models

# Create your models here.

class TASK(models.Model):
    TASK_NAME = models.CharField(max_length=50)
    IS_COMPLETED = models.BooleanField(default=False)
