
from django.shortcuts import render, HttpResponse
from django.views.generic.base import View


# Create your views here.
class HomeView(View):
    template_name = 'index.html'

    def get(self, request):
        return render(request, self.template_name)

class LoginView(View):
    template_name = 'login.html'

    def get(self, request):
        return render(request, self.template_name)



# def HomeView(request):
#     return render(request, 'index.html')