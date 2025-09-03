from django.shortcuts import render

def home(request):
    return render(request,"core/home.html")

def qsomos(request):
    return render(request,"core/qsomos.html")

def gallery(request):
    return render(request,"core/gallery.html")

def noticias(request):
    return render(request,"core/noticias.html")
