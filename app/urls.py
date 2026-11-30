from django.urls import path
from . import views

urlpatterns = [

    # =====================================
    # ADMIN SIDE URLS
    # =====================================

    path('', views.home, name='home'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('doctors/', views.doctors, name='doctors'),

    path('patients/', views.patients, name='patients'),

    path('appointments/', views.appointments, name='appointments'),

    path('register/', views.register, name='register'),

    path('login/', views.login, name='login'),

    path('logout/', views.logout, name='logout'),


    # =====================================
    # USER SIDE URLS
    # =====================================

    path('user/', views.user_home, name='user_home'),

    path('user/about/', views.user_about, name='user_about'),

    path('user/contact/', views.user_contact, name='user_contact'),

    path('user/doctors/', views.user_doctors, name='user_doctors'),

    path('user/departments/', views.user_departments, name='user_departments'),

    path('user/register/', views.user_register, name='user_register'),

    path('user/login/', views.user_login, name='user_login'),

    path('user/logout/', views.user_logout, name='user_logout'),

    path('user/profile/', views.user_profile, name='user_profile'),

    path('user/book-appointment/', views.book_appointment, name='book_appointment'),

    path('user/my-appointments/', views.my_appointments, name='my_appointments'),

    path('user/my-prescriptions/', views.my_prescriptions, name='my_prescriptions'),

    path('user/my-payments/', views.my_payments, name='my_payments'),

]