# Create your views here.
from django.db import connection
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views import View

from .forms import StudentForm, TeacherForm
from .models import Event
from account.models import Student, Teacher, User


class HomeView(View):
    template_name = 'home.html'

    def get(self, request):
        return render(request, self.template_name)


class RegisterStudent(View):
    template_name = 'create_student.html'

    def get(self, request):
        form = StudentForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return  redirect(reverse('registration:home'))
        return render(request, self.template_name, {'form': form})


class RegisterTeacher(View):
    template_name = 'create_teacher.html'
    def get(self, request):
        form = TeacherForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('registration:home'))
        return render(request, self.template_name, {'form': form})



class Login(View):
    template_name = 'login.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = User.objects.get(pk=username)
            if user.password == password:
                request.session['username'] = user.username
                request.session['type'] = user.type
                return redirect(reverse('registration:home'))
        except User.DoesNotExist:
            user = None

        return render(request, self.template_name, {'msg': 'Incorrect username or password'})


class EditProfile(View):
    template_name = 'edit_profile.html'

    def get(self, request):
        if request.session['type'] == 'S':
            student = Student.objects.get(pk=request.session['username'])
            form = StudentForm(instance=student)
        else:
            teacher = Teacher.objects.get(pk=request.session['username'])
            form = TeacherForm(instance=teacher)
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        if request.session['type'] == 'S':
            student = Student.objects.get(pk=request.session['username'])
            form = StudentForm(request.POST, instance=student)
        else:
            teacher = Teacher.objects.get(pk=request.session['username'])
            form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
        return render(request, 'home.html')


class LogOff(View):
    template_name = 'logoff.html'

    def get(self, request):
        del request.session['username']
        del request.session['type']
        return redirect(reverse('registration:home'))


class CreateEvent(View):
    template_name = 'create_event.html'

    def get(self, request):
        return render(request, self.template_name)


class DisplayEvents(View):
    template_name = 'display_events.html'

    def get(self, request):
        studentLoggedIn = Student.objects.get(pk=request.session['username'])
        not_attended_events = Event.objects.exclude(student=studentLoggedIn)
        print(not_attended_events)
        return render(request, self.template_name, {'events': not_attended_events})


class AttendEventView(View):
    template_name = 'attend_event.html'

    def get(self, request, event_id):
        event = Event.objects.get(pk=event_id)
        return render(request, self.template_name, {'event': event})

    def post(self, request, event_id):

        status = bool(int(request.POST['status']))
        username = request.session['username']

        if status == 0:
            return redirect('registration:display_available_events')

        with connection.cursor() as cursor:
            cursor.callproc('attend_event', [event_id, username])
            result = cursor.fetchall()

            if result and result[0][0] == 'Registration Successful':
                return redirect('registration:display_available_events')

        return render(request, self.template_name, {'error': result})