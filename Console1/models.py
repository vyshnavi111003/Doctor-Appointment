# from django.db import models
# from datetime import datetime
#
# # Create your models here.
# # class Category(models.Model):
# #     primary_specialization = models.CharField(max_length=100)
# #
# #     def __str__(self):
# #         return self.primary_specialization
# #
# # class Sub_Category(models.Model):
# #     category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
# #     sub_specialization = models.CharField(max_length=100)
# #     def __str__(self):
# #         return self.sub_specialization
#
# class DoctorInformation(models.Model):
#     Employee_id = models.CharField(max_length=10, null=True, blank=True)
#     full_name = models.CharField(max_length=100, null=True, blank=True)
#     gender = models.CharField(max_length=10, null=True, blank=True)
#     date_of_birth = models.DateField(null=True, blank=True,default=datetime.now)
#     profile_image = models.ImageField(blank=True,null=True,default='default.jpg')
#     About_doctor = models.TextField()
#
#     # category = models.ForeignKey(Category, on_delete=models.CASCADE,null=True, blank=True)
#     # sub_category = models.ForeignKey(Sub_Category, on_delete=models.CASCADE,null=True, blank=True)
#
#     primary_specialization = models.CharField(max_length=30, null=True, blank=True,default='0.00')
#     sub_specialization = models.CharField(max_length=30, null=True, blank=True,default='0.00')
#     department = models.CharField(max_length=30, null=True, blank=True)
#     qualification_choices = [('MBBS', 'MBBS'), ('MD', 'MD'), ('MS', 'MS'), ('DM', 'DM')]
#     qualification = models.CharField(max_length=100,null=True,blank=True, choices=qualification_choices)
#     years_of_experience = models.IntegerField(null=True, blank=True)
#     medical_registration_number = models.CharField(max_length=30, null=True, blank=True)
#     medical_council_name_choices = [('State', 'State'), ('National', 'National')]
#     medical_council_name = models.CharField(max_length= 100, choices=medical_council_name_choices,null=True, blank=True)
#     official_email = models.EmailField(max_length=30, null=True, blank=True)
#     mobile_number = models.CharField(max_length=15)
#     alternate_number = models.CharField(max_length=15)
#     consultation_languages = models.CharField(max_length=100, null=True, blank=True)
#     emergency_contact_number = models.CharField(max_length=15)
#     employment_type_choices = [('Full-time', 'Full-time'), ('Consultant', 'Consultant'), ('Visiting', 'Visiting')]
#     employment_type = models.CharField(max_length=100,null=True,blank=True, choices=employment_type_choices)
#     hospital_name = models.CharField(max_length=100, null=True, blank=True)
#     location = models.CharField(max_length=100, null=True, blank=True)
#     cabin_number = models.CharField(max_length=10, null=True, blank=True)
#     shift_timings = models.CharField(max_length=50, null=True, blank=True)
#     on_call_availability_choices = [('Yes', 'Yes'), ('No', 'No')]
#     on_call_availability = models.CharField(max_length=10, choices=on_call_availability_choices)
#
#     def __str__(self):
#         return self.Employee_id


from django.db import models
from datetime import date

class Category(models.Model):
    primary_specialization = models.CharField(max_length=100)

    def __str__(self):
        return self.primary_specialization
class Sub_Category(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name='subcategories')
    sub_specialization = models.CharField(max_length=100)

    def __str__(self):
        return self.sub_specialization

class Category1(models.Model):
    qualification_options = models.CharField(max_length=50, null=True, blank=True)
    def __str__(self):
        return self.qualification_options

class Sub_Category1(models.Model):
    category1 = models.ForeignKey(Category1, on_delete=models.CASCADE, related_name='subcategories1')
    department = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return self.department

class Doctor_Information(models.Model):
    Employee_id=models.CharField(max_length=10,null=True,blank=True)
    full_name=models.CharField(max_length=100,null=True,blank=True)
    gender = models.CharField(max_length=10,null=True,blank=True)
    date_of_birth=models.DateField(null=True,blank=True,default=date.today)
    profile_image=models.ImageField(null=True,blank=True)
    About_doctor=models.TextField()

    category = models.ForeignKey(Category, on_delete=models.CASCADE,null=True,blank=True)
    sub_category = models.ForeignKey(Sub_Category, on_delete=models.CASCADE,null=True,blank=True)

    category1 = models.ForeignKey(Category1, on_delete=models.CASCADE, null=True, blank=True)
    sub_category1 = models.ForeignKey(Sub_Category1, on_delete=models.CASCADE, null=True, blank=True)

    years_of_experience=models.IntegerField(null=True,blank=True)
    medical_registration_number=models.CharField(max_length=50,null=True,blank=True)
    medical_council_name_choices=[('State','State'),('National','National')]
    medical_council_name=models.CharField(max_length=50,choices=medical_council_name_choices)
    official_email=models.EmailField(max_length=30,null=True,blank=True)
    mobile_number=models.CharField(max_length=15,null=True,blank=True)
    alternate_number=models.CharField(max_length=15,null=True,blank=True)
    consultation_languages=models.CharField(max_length=100,null=True,blank=True)
    emergency_contact_number=models.CharField(max_length=15,null=True,blank=True)
    employement_type_choices=[('Full-time','Full-time'),('Consultant','Consultant'),('Visiting','Visiting')]
    Employment_type=models.CharField(max_length=50,choices=employement_type_choices)
    hospital_name=models.CharField(max_length=100,null=True,blank=True)
    location=models.CharField(max_length=100,null=True,blank=True)
    Room_number=models.CharField(max_length=10,null=True,blank=True)
    shift_timings=models.CharField(max_length=50,null=True,blank=True)
    on_call_availability_choices=[('Yes','Yes'),('No','No')]
    on_call_availability=models.CharField(max_length=10,choices=on_call_availability_choices)

    def __str__(self):
        return self.full_name