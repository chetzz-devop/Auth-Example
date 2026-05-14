from django.db import models


class Task(models.Model):
    name = models.CharField(max_length=400)
    time = models.TimeField(null=True, blank=True)
    decs = models.TextField(null=True, blank=True)
