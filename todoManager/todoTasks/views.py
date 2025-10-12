from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse, FileResponse
from django.shortcuts import get_object_or_404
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

def delete(request, id):
    if request.method == "POST":
        # task = todoTasks.objects.get(id=id)
        task = get_object_or_404(todoTasks, id=id)
        task.delete()
        messages.success(request,"Task Deleted!")
    else:
        messages.error(request,"Delete action failed!")
        
    return redirect("home")

def update(request, id):
    task = get_object_or_404(todoTasks, id=id)
    if request.method == "POST":
        form = TodoTaskForm(request.POST, instance=task) # bind data to existing object
        if form.is_valid():
            form.save()
            messages.success(request, "Task update successfully!")
            return redirect("home")
        else:
            messages.error(request, "Task update failed!")
            return render(request, "todoTasks/task.html", {"form":form,"task": task})
    else:
        form =TodoTaskForm(instance=task)
             
    return render(request, "todoTasks/task.html", context={"form":form,"task":task})