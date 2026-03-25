from django.shortcuts import render

# Create your views here.
def Home(request):
    return render(request, "index.html")

def About(request):
    return render(request, "about.html")

def Services(request):
    return render(request, "services.html")

def Contact(request):
    return render(request, "contact.html")

def Properties(request):
    return render(request, "properties.html")

def Property4(request):
    return render(request, "property4.html")

def Index(request):
    return render(request, "index.html")
