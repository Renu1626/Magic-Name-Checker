from django.db import models

class NameEntry(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    count = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.name} - {self.gender}"