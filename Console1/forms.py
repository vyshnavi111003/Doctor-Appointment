from django import forms
from .models import Doctor_Information,Category,Sub_Category,Category1,Sub_Category1

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'
        widgets = {
            'primary_specialization': forms.TextInput(attrs={'class':'form-control'})
        }

class SubCategoryForm(forms.ModelForm):
    class Meta:
        model = Sub_Category
        fields = '__all__'
        widgets = {
            'category': forms.Select(attrs={'class':'form-control'}),
            'sub_specialization': forms.TextInput(attrs={'class':'form-control'})
        }

class CategoryForm1(forms.ModelForm):
    class Meta:
        model = Category1
        fields = '__all__'
        widgets = {
            'qualification_options': forms.TextInput(attrs={'class':'form-control'})
        }

class SubCategoryForm1(forms.ModelForm):
    class Meta:
        model = Sub_Category1
        fields = '__all__'
        widgets = {
            'category1': forms.Select(attrs={'class':'form-control'}),
            'department': forms.TextInput(attrs={'class':'form-control'})
        }

class Doctor_InformationForm(forms.ModelForm):
    class Meta:
        model = Doctor_Information
        # fields = ['Employee_id','profile_image','full_name','gender','department','mobile_number']
        fields = '__all__'
        widgets = {
            'profile_image':forms.FileInput(attrs={'class':'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'sub_category': forms.Select(attrs={'class': 'form-control'}),
            'full_name':forms.TextInput(attrs={'class':'form-control'}),
            'gender':forms.TextInput(attrs={'class':'form-control'}),
            'department':forms.TextInput(attrs={'class':'form-control'}),
            'mobile_number':forms.TextInput(attrs={'class':'form-control'}),
        }