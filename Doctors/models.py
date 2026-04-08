# from django.db import models
# from datetime import datetime
# # Create your models here.
# class Doctor(models.Model):
#     name = models.CharField(max_length=100)
#     phone = models.CharField(max_length=15)
#     email = models.EmailField()
#     image = models.ImageField(blank=False, null=False)
#     specialization = models.CharField(max_length=100)
#     qualification = models.CharField(max_length=100, null=False, blank=False)
#     experience = models.IntegerField()
#     consultation_fee = models.DecimalField(max_digits=6, decimal_places=2)
#     available = models.BooleanField(default=True)
#
#
#     def __str__(self):
#         return self.name
