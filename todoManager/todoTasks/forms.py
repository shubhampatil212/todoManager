from django import forms
from .models import todoTasks

class TodoTaskForm(forms.ModelForm):
    class Meta:
        model = todoTasks
        fields = ['taskName', 'is_completed']
