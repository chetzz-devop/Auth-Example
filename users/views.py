from django.shortcuts import render, redirect
from .forms import RegForm
from django.contrib import messages


def regform(request):
    reg = RegForm()
    if request.method == 'POST':
        reg = RegForm(request.POST or None)
        if reg.is_valid():
            reg.save()
            username = messages.get_messages('username')
            messages.success(request, f"Welcome Home {username} 🎉")

            return redirect('disp')
    return render(request, 'userapp/reg.html', {'reg': reg})
# Create your views here.
