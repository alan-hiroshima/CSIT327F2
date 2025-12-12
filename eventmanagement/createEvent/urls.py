from . import views
from django.urls import path

app_name = 'registration'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('createStudent', views.RegisterStudent.as_view(), name='create_student'),
    path('createTeacher', views.RegisterTeacher.as_view(), name='create_teacher'),
    path('login', views.Login.as_view(), name='login'),
    path('editProfile', views.EditProfile.as_view(), name='edit_profile'),
    path('logOff', views.LogOff.as_view(), name='logoff'),
    path('createEvent', views.CreateEvent.as_view(), name='create_event'),
    path('display_events/', views.DisplayEvents.as_view(), name='display_events'),
    path('<int:event_id>/attend/', views.AttendEventView.as_view(), name='attend_event'),
]