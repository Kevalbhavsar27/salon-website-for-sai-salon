from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')

def wedding(request):
    return render(request, 'wedding.html')

def review(request):
    return render(request, 'review.html')

def contact(request):
    return render(request, 'contact.html')