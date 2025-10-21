from django.db import models
from django.conf import settings


class todoTasks(models.Model):
    taskName = models.CharField(null=False, max_length=50)
    is_completed = models.BooleanField(default=False)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='tasks'
    )
    
    def __str__(self):
        return f"{self.id} - {self.taskName} - {self.is_completed}"
    
    class Meta:
        verbose_name = "Todo Task"
        verbose_name_plural = "Todo Tasks" 
        ordering = ["id"]