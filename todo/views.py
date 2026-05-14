from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Task
from .forms import detail_form


def task(request):
    task1 = Task.objects.all()
    context = {'tasks': task1}
    return render(request, 'todoapp/task.html', context)


def detail_task(request, id):
    detail = Task.objects.get(id=id)
    details_entry = detail_form(request.POST or None, instance=detail)
    if request.method == 'POST':
        if details_entry.is_valid():
            details_entry.save()
            return redirect('task')
    else:
        details_entry = detail_form(instance=detail)

    context = {'details': details_entry}
    return render(request, 'todoapp/detail.html', context)


def add_task(request):
    details_entry = detail_form(request.POST or None)
    if request.method == 'POST':
        if details_entry.is_valid():
            details_entry.save()
            return redirect('task')
    else:
        details_entry = detail_form()
    print("add new tasks")
    context = {'details': details_entry}
    return render(request, 'todoapp/detail.html', context)


def delete_task(request, id):
    detail = Task.objects.get(id=id)
    if request.method == 'POST':
        detail.delete()
        return redirect('task')
    return render(request, 'todoapp/del.html', {'details': detail})
