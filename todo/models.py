from django.db import models

class Todo(models.Model):
    title = models.CharField(max_length=100)
    due_date = models.DateField()
    is_done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['is_done', 'due_date']

    def __str__(self):
        return self.title
