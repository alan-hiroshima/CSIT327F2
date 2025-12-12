
from django.urls import path
from . import views

app_name = 'account'

urlpatterns = [
    # path('', views.LoginView.as_view(), name='login')

    path('', views.HomeView.as_view(), name='home'),
    path('account', views.LoginView.as_view(), name='login')

]