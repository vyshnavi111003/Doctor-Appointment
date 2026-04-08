# from django.db import models
# from datetime import datetime
# # Create your models here.
# class Patient(models.Model):
#     patient_name = models.CharField(max_length=100)
#     id = models.IntegerField()
#     age = models.IntegerField()
#     image = models.ImageField(blank=False, null=False)
#     email = models.EmailField()
#     blood_group = models.CharField(max_length=30, blank=False)
#     gender = models.CharField(max_length=10)
#     phone = models.CharField(max_length=15)
#     problem = models.TextField()
#     appointment_time = models.DateTimeField(default=datetime.now, blank=True)
#
#     def __str__(self):
#         return self.id