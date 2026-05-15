from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Anime
from .forms import Form


def disp(request):
    disp = Anime.objects.all()
    return render(request, 'animeapp/disp.html', {'disp': disp})


def create(request):
    create_form = Form()
    if request.method == 'POST':
        create_form = Form(request.POST or None)
        if create_form.is_valid():
            create_form.save()
            return redirect('disp')
    return render(request, 'animeapp/create.html', {'create_form': create_form})


def update(request, id):
    item = Anime.objects.get(id=id)
    update_form = Form(instance=item)
    if request.method == 'POST':
        update_form = Form(request.POST or None, instance=item)
        if update_form.is_valid():
            update_form.save()
            return redirect('disp')
    return render(request, 'animeapp/update.html', {'update_form': update_form})


def delete(request, id):
    item = Anime.objects.get(id=id)
    if request.method == 'POST':
        item.delete()
        return redirect('disp')
    return render(request, 'animeapp/delete.html', {'item': item})
