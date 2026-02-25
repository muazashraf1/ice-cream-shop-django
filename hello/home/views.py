from django.shortcuts import render, HttpResponse
from datetime import datetime
from home.models import Contact
from django.contrib import messages

# Create your views here.


def index(request):
    context = {"variable": "This is my variable"}

    messages.success(request, "This is a text message.")
    return render(request, "home/index.html", context)
    # return HttpResponse("This is home page")


def about(request):
    return render(request, "home/about.html")


# return HttpResponse("This is About page")


def service(request):
    return render(request, "home/services.html")


# return HttpResponse("This is Services page")


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        desc = request.POST.get("desc")
        contact = Contact(
            name=name, email=email, phone=phone, desc=desc, date=datetime.today()
        )

        contact.save()
        messages.success(request, "Your message has been sent.")
    return render(request, "home/contact.html")


# return HttpResponse("This is contact page")
