from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse, FileResponse
from django.contrib import messages

from . models import todoTasks
from .forms import TodoTaskForm

def homePage(request):
    tasks = todoTasks.objects.all()
    return render(request, "todoTasks/home.html", context={"tasks":tasks})


def contact(request):
    return render(request, "todoTasks/contact.html")

def about(request):
    return render(request, "todoTasks/about.html")

def create(request):
    # if request.method == "POST":
    #     taskName = request.POST.get("taskName")
    #     is_completed = request.POST.get("is_completed")
    #     if is_completed == "on":
    #         is_completed = True
    #     else:
    #         is_completed = False
            
    #     tasks = todoTasks.objects.create(taskName=taskName, is_completed=is_completed)
    #     tasks.save()
    if request.method == "POST":
        form = TodoTaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Task created successfully!")
        else:
            messages.error(request, "Invalid/Missing Field(s)!")
    return redirect("home")

    