from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from .models import ToDoList, Item

def index(response, id):
  #return HttpResponse(f"Hello, world. You're at the main index with ID: {id}")
  return HttpResponse("<h1>Hello, world. You're at the main index with ID: %s </h1>" %id)

def page(request, id):
  ls = ToDoList.objects.get(id=id)
  item = ls.items.get(id=1)
  return HttpResponse("<h1>%s</h1><br><p>%s</p>" %(ls.name, item.text))