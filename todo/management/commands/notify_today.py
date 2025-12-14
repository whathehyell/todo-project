from django.core.management.base import BaseCommand
from todo.models import Todo
from datetime import date

class Command(BaseCommand):
    help = '오늘 마감 Todo 알림'

    def handle(self, *args, **kwargs):
        today = date.today()
        todos = Todo.objects.filter(due_date=today, is_done=False)

        if todos.exists():
            self.stdout.write('📢 오늘 마감 Todo')
            for todo in todos:
                self.stdout.write(f'- {todo.title}')
        else:
            self.stdout.write('오늘 마감 Todo 없음')
