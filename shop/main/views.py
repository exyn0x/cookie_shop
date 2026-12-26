from django.http import HttpRequest, \
                        HttpResponse
from django.shortcuts import render
from cookies import models

# Create your views here.

def home(request: HttpRequest) -> HttpResponse:
    cookies = models.Cookie.objects \
        .filter(is_available=True)[:10]
        
    return render(request, 'main/home.html', 
                  context={'cookies': cookies})
