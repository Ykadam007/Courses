
from django.shortcuts import render, redirect
from .forms import CourseModelForm
from .models import Course

# Create your views here.
def home(request):
    template_name ='base.html'
    context ={}
    return render(request, template_name, context)

def add(request):
    if request.method =="GET":
        form = CourseModelForm()
        template_name = 'CourseApp/add.html'
        context ={"form":form}
        return render(request, template_name, context)
    elif request.method =="POST":
        form = CourseModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/show/")

def show(request):
    course_obj = Course.objects.all()
    template_name ='CourseApp/show.html'
    context ={'course_obj':course_obj}
    return render(request, template_name, context)

def update(request,i):
    course_obj = Course.objects.get(id=i)
    if request.method =="GET":
        form = CourseModelForm(instance=course_obj)
        template_name = "CourseApp/add.html"
        context ={'form':form}
        return render(request, template_name, context)
    elif request.method =="POST":
        form = CourseModelForm(request.POST,instance=course_obj)
        if form.is_valid():
            form.save()
            return redirect('/show/')

def delete(request,j):
    course_obj = Course.objects.get(id =j)
    course_obj.delete()
    return redirect('/show/')
