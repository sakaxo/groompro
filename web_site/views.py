from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'web_site/pages/index.html')


def about(request):
    return render(request, 'web_site/pages/about.html')

def contact(request):
    return render(request, 'web_site/pages/contact.html')

def services(request):
    return render(request, 'web_site/pages/services.html')

def appointment(request):
    return render(request, 'web_site/pages/appointment.html')