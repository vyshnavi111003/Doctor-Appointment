# from django.urls import path
# from .import views
# urlpatterns=[
#     path('', views.showAllDoctors, name='showDoctors'),
#     path('doctor/<int:pk>', views.doctorDetails,name='DoctorDetails'),
#     path('addDoctor/',views.addDoctorDetails,name='AddDoctor'),
#     path('updateDoctor/<int:pk>',views.updateDoctorDetails,name='UpdateDoctor'),
#     path('deleteDoctor/<int:pk>',views.deleteDoctorDetails,name='DeleteDoctor'),
#
#     path('doctorList/', views.doctorList, name="doctorList"),
#     path('doctorDelete/<int:id>/', views.doctorDelete, name="doctorDelete"),
#     path('doctordelete1/', views.doctorDelete1, name="doctorDelete1"),
#     path('EditDoctor/<int:pk>/', views.EditDoctor, name="EditDoctor"),
#     path('doctor-details-json/<int:pk>/', views.doctorDetailsJson, name='doctorDetailsJson'),
#
#     path('add_Doctor', views.add_Doctor, name='add_Doctor'),
#
#     path('search/', views.searchBar, name='search'),
#
#
# ]


from django.urls import path
from .import views
urlpatterns=[
    path('', views.showAllDoctors, name='ShowDoctors'),
    path('doctor/<int:pk>', views.doctorDetailsFunctions,name='DoctorDetails'),
    path('addDoctor/',views.addDoctorDetails,name='AddDoctor'),
    path('updateDoctor/<int:pk>',views.updateDoctorDetails,name='UpdateDoctor'),
    path('deleteDoctor/<int:pk>',views.deleteDoctorDetails,name='DeleteDoctor'),

    path('doctorList/', views.doctorList, name="doctorList"),
    path('doctorDelete/<int:id>/', views.doctorDelete, name="doctorDelete"),
    path('doctordelete1/', views.doctorDelete1, name="doctorDelete1"),
    path('EditDoctor/<int:pk>/', views.EditDoctor, name="EditDoctor"),
    path('doctor-details-json/<int:pk>/', views.doctorDetailsJson, name='doctorDetailsJson'),

    path('add_Doctor', views.add_Doctor, name='add_Doctor'),

    path('search/', views.searchBar, name='search'),


]
