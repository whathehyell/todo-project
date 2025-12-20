from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo
from datetime import date


def todo_list(request):
    todos = Todo.objects.all()
    today = date.today()

    today_todos = Todo.objects.filter(
        due_date=today,
        is_done=False
    )

    return render(request, 'todo/list.html', {
        'todos': todos,
        'today_todos': today_todos,
    })

def add_todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        due_date = request.POST.get('due_date')

        Todo.objects.create(
            title=title,
            due_date=due_date
        )
    return redirect('/')

def delete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.delete()
    return redirect('/')

def complete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.is_done = True
    todo.save()
    return redirect('/')


