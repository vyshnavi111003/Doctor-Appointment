# from django.shortcuts import render, redirect, get_object_or_404
# from django.http import HttpResponseRedirect
# from .forms import DoctorForms
# # Create your views here.
# from .models import DoctorInformation
#
# def showAllDoctors(request):
#     Doctors = DoctorInformation.objects.all()
#     # context = {
#     #     'Doctors': Doctors
#     # }
#     return render(request,'showDoctors.html',{'Doctors':Doctors})
#
# def doctorDetails(request, pk):
#     doctor= DoctorInformation.objects.get(id=pk)
#     # context={
#     #     'Doctor': Doctor
#     # }
#     return render(request, 'doctorDetails.html',{'doc': doctor})
#
# def addDoctorDetails(request):
#     form=DoctorForms()
#     if request.method == 'POST':
#         form = DoctorForms(request.POST,request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect('showDoctors')
#
#     context = {
#         'form':form,
#     }
#     return render(request,'addDoctor.html',context)
#
#
# def updateDoctorDetails(request, pk):
#     product = DoctorInformation.objects.get(id=pk)
#     form = DoctorForms(instance=product)
#
#     if request.method == 'POST':
#         form = DoctorForms(request.POST, request.FILES, instance=product)
#         if form.is_valid():
#             form.save()
#             return  redirect('showDoctors')
#
#     context = {
#         'form': form
#     }
#
#     return render(request, 'updateDoctor.html', context)
#
# def deleteDoctorDetails(request,pk):
#     doctor= DoctorInformation.objects.get(id=pk)
#     doctor.delete()
#     return redirect('showDoctors')
#
#
#
# def doctorList(request):
#     doctor = DoctorInformation.objects.all()
#     return render(request, 'doctorList.html', {'doctor': doctor})
#
#
# def doctorDelete(request, id):
#     doctor = get_object_or_404(DoctorInformation, id=id)
#     if request.method == "POST":
#         doctor.delete()
#         return redirect('doctorList')
#     return redirect('doctorList')
#
#
# def doctorDelete1(request):
#     id = request.session.get('id')
#     x = DoctorInformation.objects.get(id=id)
#     if x:
#         x.delete()
#         return redirect("doctorList")
#     return render(request, "doctorList.html")
#
#
# def EditDoctor(request, pk):
#     doctor = get_object_or_404(DoctorInformation, id=pk)
#
#     if request.method == 'POST':
#         form = DoctorForms(request.POST, request.FILES, instance=doctor)
#         if form.is_valid():
#             form.save()
#             return redirect('doctorList')
#     else:
#         # If it's a GET request, redirect back to doctorList
#         return redirect('doctorList')
#
#     return redirect('doctorList')
#
#
# from django.http import JsonResponse
#
#
# def doctorDetailsJson(request, pk):
#     doctor = get_object_or_404(DoctorInformation, id=pk)
#
#     # Convert the doctor object to a dictionary for JSON response
#     data = {
#         'id': doctor.id,
#         'Employee_id': doctor.Employee_id,
#         'full_name': doctor.full_name,
#         'gender': doctor.gender,
#         'date_of_birth': doctor.date_of_birth.strftime('%b. %d, %Y') if doctor.date_of_birth else '',
#         'About_doctor': doctor.About_doctor,
#         'primary_specialization': doctor.primary_specialization,
#         'sub_specialization': doctor.sub_specialization,
#         'department': doctor.department,
#         'qualification_options': doctor.qualification_options,
#         'years_of_experience': doctor.years_of_experience,
#         'medical_registration_number': doctor.medical_registration_number,
#         'medical_council_name': doctor.medical_council_name,
#         'official_email': doctor.official_email,
#         'mobile_number': doctor.mobile_number,
#         'alternate_number': doctor.alternate_number,
#         'consultation_languages': doctor.consultation_languages,
#         'emergency_contact_number': doctor.emergency_contact_number,
#         'Employment_type': doctor.Employment_type,
#         'hospital_name': doctor.hospital_name,
#         'location': doctor.location,
#         'Room_number': doctor.Room_number,
#         'shift_timings': doctor.shift_timings,
#         'on_call_availability': doctor.on_call_availability,
#         'profile_image': doctor.profile_image.url if doctor.profile_image else '',
#     }
#     return JsonResponse(data)
#
#
# from django.contrib import messages
# from datetime import datetime
# from django.shortcuts import redirect, render
# from .models import DoctorInformation
# from .forms import DoctorForms
#
#
# def add_Doctor(request):
#     if request.method == 'POST':
#         try:
#             # Create a new Doctor_Information instance
#             doctor = DoctorInformation()
#
#             # Basic Information
#             doctor.Employee_id = request.POST.get('Employee_id')
#             doctor.full_name = request.POST.get('full_name')
#             doctor.gender = request.POST.get('gender')
#
#             # Handle date of birth
#             dob = request.POST.get('date_of_birth')
#             if dob:
#                 doctor.date_of_birth = datetime.strptime(dob, '%Y-%m-%d').date()
#
#             doctor.About_doctor = request.POST.get('About_doctor')
#
#             # Professional Information
#             doctor.primary_specialization = request.POST.get('primary_specialization')
#             doctor.sub_specialization = request.POST.get('sub_specialization')
#             doctor.department = request.POST.get('department')
#             doctor.qualification_options = request.POST.get('qualification_options')
#
#             years_exp = request.POST.get('years_of_experience')
#             if years_exp:
#                 doctor.years_of_experience = int(years_exp)
#
#             doctor.medical_registration_number = request.POST.get('medical_registration_number')
#             doctor.medical_council_name = request.POST.get('medical_council_name')
#
#             # Contact Information
#             doctor.official_email = request.POST.get('official_email')
#             doctor.mobile_number = request.POST.get('mobile_number')
#             doctor.alternate_number = request.POST.get('alternate_number')
#             doctor.consultation_languages = request.POST.get('consultation_languages')
#             doctor.emergency_contact_number = request.POST.get('emergency_contact_number')
#
#             # Work Information
#             doctor.Employment_type = request.POST.get('Employment_type')
#             doctor.hospital_name = request.POST.get('hospital_name')
#             doctor.location = request.POST.get('location')
#             doctor.Room_number = request.POST.get('Room_number')
#             doctor.shift_timings = request.POST.get('shift_timings')
#             doctor.on_call_availability = request.POST.get('on_call_availability')
#
#             # Handle image upload
#             if 'profile_image' in request.FILES:
#                 doctor.profile_image = request.FILES['profile_image']
#
#             # Save to database
#             doctor.save()
#
#             # Add success message
#             messages.success(request, 'Doctor added successfully!')
#
#             # Redirect to doctorList
#             return redirect('doctorList')
#
#         except Exception as e:
#             # Print error for debugging
#             print(f"Error in add_Doctor: {str(e)}")
#             messages.error(request, f'Error adding doctor: {str(e)}')
#             return redirect('doctorList')
#
#     # For GET requests, redirect to doctorList
#     return redirect('doctorList')
#
# def searchBar(request):
#     if request.method == 'GET':  # get = Get => True
#         query = request.GET.get('query')  # query = 999, ABC, ABC99, ABC99$#$#
#         if query:  # True
#             doctors = DoctorInformation.objects.filter(full_name__icontains=query)  # 999 = 4 records found
#             return render(request, 'searchbar.html', {"doctors": doctors})
#         else:
#             print("No Products Found to show in the Database")
#             return render(request, 'searchbar.html', {})



from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect, JsonResponse
from django.contrib import messages
from datetime import datetime

from .forms import Doctor_InformationForm
from .models import Doctor_Information, Category, Sub_Category,Category1,Sub_Category1
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage

from django.contrib.auth.decorators import login_required

# -------------------------------
# Show All Doctors
# -------------------------------
def showAllDoctors(request):
    doctors = Doctor_Information.objects.all()
    page_num = request.GET.get('page')  # Creating the Total Page
    paginator = Paginator(doctors, 1)  # Setting total number of products in a page : 3

    try:
        doctors = paginator.page(page_num)  #
    except PageNotAnInteger:
        doctors = paginator.page(1)
    except EmptyPage:
        doctors = paginator.page(paginator.num_pages)
    return render(request, 'showDoctors.html', {'doctors': doctors})


# -------------------------------
# Doctor Details Page
# -------------------------------
def doctorDetailsFunctions(request, pk):
    doctor = Doctor_Information.objects.get(id=pk)
    return render(request, 'doctorDetails.html', {'doc': doctor})


# -------------------------------
# Add Doctor Using Form
# -------------------------------
@login_required(login_url='accounts/login')
def addDoctorDetails(request):
    form = Doctor_InformationForm()

    if request.method == 'POST':
        form1 = Doctor_InformationForm(request.POST, request.FILES)

        if form1.is_valid():
            form1.save()
            return redirect('ShowDoctors')

    context = {'form': form}
    return render(request, 'addDoctor.html', context)


# -------------------------------
# Update Doctor
# -------------------------------
@login_required(login_url='accounts/login')
def updateDoctorDetails(request, pk):

    doctor = Doctor_Information.objects.get(id=pk)
    form = Doctor_InformationForm(instance=doctor)

    if request.method == 'POST':
        form = Doctor_InformationForm(request.POST, request.FILES, instance=doctor)

        if form.is_valid():
            form.save()
            return redirect('ShowDoctors')

    context = {'form': form}
    return render(request, 'updateDoctor.html', context)


# -------------------------------
# Delete Doctor
# -------------------------------
@login_required(login_url='accounts/login')
def deleteDoctorDetails(request, pk):

    doctor = Doctor_Information.objects.get(id=pk)
    doctor.delete()

    return redirect('ShowDoctors')

@login_required(login_url='accounts/login')
def deleteDoctor(request, pk):

    doctor = Doctor_Information.objects.get(id=pk)
    doctor.delete()

    return redirect('ShowDoctors')


# -------------------------------
# Doctor List
# -------------------------------
def doctorList(request):

    doctors = Doctor_Information.objects.all()
    categories = Category.objects.all()
    subcategories = Sub_Category.objects.all()
    categories1 = Category1.objects.all()  # Fixed variable name
    subcategories1 = Sub_Category1.objects.all()  # Fixed variable name

    return render(request, 'doctorList.html', {
        'doctor': doctors,
        'categories': categories,
        'subcategories': subcategories,
        'categories1': categories1,  # Fixed
        'subcategories1': subcategories1,  # Fixed
    })


# -------------------------------
# Delete Doctor (POST)
# -------------------------------
@login_required(login_url='accounts/login')
def doctorDelete(request, id):

    doctor = get_object_or_404(Doctor_Information, id=id)

    if request.method == "POST":
        doctor.delete()

    return redirect('doctorList')


# -------------------------------
# Delete Using Session
# -------------------------------
@login_required(login_url='accounts/login')
def doctorDelete1(request):

    id = request.session.get('id')

    x = Doctor_Information.objects.get(id=id)

    if x:
        x.delete()
        return redirect("doctorList")

    return render(request, "doctorList.html")


# -------------------------------
# Edit Doctor
# -------------------------------
@login_required(login_url='accounts/login')
def EditDoctor(request, pk):

    doctor = get_object_or_404(Doctor_Information, id=pk)

    if request.method == 'POST':

        form = Doctor_InformationForm(request.POST, request.FILES, instance=doctor)

        if form.is_valid():
            form.save()
            return redirect('doctorList')

    else:
        return redirect('doctorList')

    return redirect('doctorList')


# -------------------------------
# Doctor Details JSON (Modal)
# -------------------------------
def doctorDetailsJson(request, pk):

    doctor = get_object_or_404(Doctor_Information, id=pk)

    data = {

        'id': doctor.id,
        'Employee_id': doctor.Employee_id,
        'full_name': doctor.full_name,
        'gender': doctor.gender,
        'date_of_birth': doctor.date_of_birth.strftime('%b. %d, %Y') if doctor.date_of_birth else '',
        'About_doctor': doctor.About_doctor,

        'primary_specialization': doctor.category.primary_specialization if doctor.category else '',
        'sub_specialization': doctor.sub_category.sub_specialization if doctor.sub_category else '',

        'qualification_options': doctor.category1.qualification_options if doctor.category1 else '',
        'department': doctor.sub_category1.department if doctor.sub_category1 else '',

        # 'department': doctor.department,
        # 'qualification_options': doctor.qualification_options,

        'years_of_experience': doctor.years_of_experience,
        'medical_registration_number': doctor.medical_registration_number,
        'medical_council_name': doctor.medical_council_name,

        'official_email': doctor.official_email,
        'mobile_number': doctor.mobile_number,
        'alternate_number': doctor.alternate_number,
        'consultation_languages': doctor.consultation_languages,
        'emergency_contact_number': doctor.emergency_contact_number,

        'Employment_type': doctor.Employment_type,
        'hospital_name': doctor.hospital_name,
        'location': doctor.location,
        'Room_number': doctor.Room_number,
        'shift_timings': doctor.shift_timings,
        'on_call_availability': doctor.on_call_availability,

        'profile_image': doctor.profile_image.url if doctor.profile_image else '',
    }

    return JsonResponse(data)


# -------------------------------
# Add Doctor (Manual Form)
# -------------------------------
@login_required(login_url='accounts/login')
def add_Doctor(request):

    categories = Category.objects.all()
    subcategories = Sub_Category.objects.all()
    categories1 = Category1.objects.all()
    subcategories1 = Sub_Category1.objects.all()

    if request.method == 'POST':

        try:

            doctor = Doctor_Information()

            doctor.Employee_id = request.POST.get('Employee_id')
            doctor.full_name = request.POST.get('full_name')
            doctor.gender = request.POST.get('gender')

            dob = request.POST.get('date_of_birth')

            if dob:
                doctor.date_of_birth = datetime.strptime(dob, '%Y-%m-%d').date()

            doctor.About_doctor = request.POST.get('About_doctor')

            category_id = request.POST.get('category')
            sub_category_id = request.POST.get('sub_category')

            if category_id:
                doctor.category = Category.objects.get(id=category_id)

            if sub_category_id:
                doctor.sub_category = Sub_Category.objects.get(id=sub_category_id)

            category1_id = request.POST.get('category1')
            sub_category1_id = request.POST.get('sub_category1')

            if category1_id:
                doctor.category1 = Category1.objects.get(id=category1_id)

            if sub_category1_id:
                doctor.sub_category1 = Sub_Category1.objects.get(id=sub_category1_id)

            # doctor.department = request.POST.get('department')
            # doctor.qualification_options = request.POST.get('qualification_options')

            years_exp = request.POST.get('years_of_experience')

            if years_exp:
                doctor.years_of_experience = int(years_exp)

            doctor.medical_registration_number = request.POST.get('medical_registration_number')
            doctor.medical_council_name = request.POST.get('medical_council_name')

            doctor.official_email = request.POST.get('official_email')
            doctor.mobile_number = request.POST.get('mobile_number')
            doctor.alternate_number = request.POST.get('alternate_number')
            doctor.consultation_languages = request.POST.get('consultation_languages')
            doctor.emergency_contact_number = request.POST.get('emergency_contact_number')

            doctor.Employment_type = request.POST.get('Employment_type')
            doctor.hospital_name = request.POST.get('hospital_name')
            doctor.location = request.POST.get('location')
            doctor.Room_number = request.POST.get('Room_number')
            doctor.shift_timings = request.POST.get('shift_timings')
            doctor.on_call_availability = request.POST.get('on_call_availability')

            if 'profile_image' in request.FILES:
                doctor.profile_image = request.FILES['profile_image']

            doctor.save()

            messages.success(request, 'Doctor added successfully!')

            return redirect('doctorList')

        except Exception as e:

            print(f"Error in add_Doctor: {str(e)}")

            messages.error(request, f'Error adding doctor: {str(e)}')

    return render(request, 'addDoctor.html', {
        'categories': categories,
        'subcategories': subcategories,
        'categories1': categories1,
        'subcategories1': subcategories1
    })


# -------------------------------
# Search Doctor
# -------------------------------
def searchBar(request):

    if request.method == 'GET':

        query = request.GET.get('query')

        if query:

            doctors = Doctor_Information.objects.filter(full_name__icontains=query)

            return render(request, 'searchbar.html', {"doctors": doctors})

        else:

            print("No Products Found to show in the Database")

            return render(request, 'searchbar.html', {})