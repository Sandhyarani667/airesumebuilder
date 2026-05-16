from django.urls import path
from . import views

urlpatterns = [

    # HOME
    path('', views.home, name='home'),

    # RESUME
    path('resume/', views.resume_form, name='resume_form'),

    # PDF
    path('download/', views.download_pdf, name='download_pdf'),

    # AUTHENTICATION
    path('register/', views.register_page, name='register'),

    path('login/', views.login_page, name='login'),

    path('logout/', views.logout_page, name='logout'),

    path('dashboard/', views.dashboard),
    
    path('delete/<int:id>/', views.delete_resume),

    path('edit/<int:id>/', views.edit_resume, name='edit_resume'),

    path('download/', views.download_pdf, name='download_pdf'),

]