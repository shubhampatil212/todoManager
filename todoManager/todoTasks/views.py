from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse, FileResponse
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.decorators import login_required


from . models import todoTasks
from .forms import TodoTaskForm

@login_required
def homePage(request):
    tasks = todoTasks.objects.filter(owner=request.user)
    return render(request, "todoTasks/home.html", context={"tasks":tasks})

# @login_required
def contact(request):
    return render(request, "todoTasks/contact.html")


def about(request):
    return render(request, "todoTasks/about.html")

@login_required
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
            task = form.save(commit=False)
            task.owner = request.user
            form.save()
            messages.success(request,"Task created successfully!")
        else:
            messages.error(request, "Invalid/Missing Field(s)!")
    return redirect("home")

@login_required
def delete(request, id):
    if request.method == "POST":
        # task = todoTasks.objects.get(id=id)
        task = get_object_or_404(todoTasks, id=id, owner=request.user)
        task.delete()
        messages.success(request,"Task Deleted!")
    else:
        messages.error(request,"Delete action failed!")
        
    return redirect("home")

@login_required
def update(request, id):
    task = get_object_or_404(todoTasks, id=id, owner=request.user)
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

class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'auth/signup.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, "Account created! Please log in.")
        return super().form_valid(form)