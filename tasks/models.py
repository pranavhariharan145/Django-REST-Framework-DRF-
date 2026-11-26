from django.db import models
from django.contrib.auth.models import User
# Models
class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(
        User,
        related_name='tasks',
        on_delete=models.CASCADE
    )
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
