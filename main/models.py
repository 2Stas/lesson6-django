from django.db import models

# Create your models here.

class Parcel(models.Model):
    sender_name = models.CharField(max_length=100)
    recipient_name = models.CharField(max_length=100)
    weight = models.FloatField()
    destination_address = models.TextField()
    status = models.CharField(max_length=50, default='Pending')
    parcel_number = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"Parcel {self.parcel_number}: {self.sender_name} to {self.recipient_name}"