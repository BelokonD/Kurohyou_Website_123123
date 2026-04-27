from django.http import HttpResponse
from django.shortcuts import render
from .models import Character


def index(request):
    characters = Character.objects.all()
    context = {"message": "Hello World", "characters": characters}
    return render(request, 'index.html', context)
