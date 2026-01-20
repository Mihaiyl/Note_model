from django.shortcuts import render
from .models import Note

def index(request):
    notes = Note.objects.all()
    return render(request, 'index.html', {'notes': notes})
