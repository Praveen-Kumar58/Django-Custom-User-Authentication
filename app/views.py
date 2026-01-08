from django.shortcuts import render
from django.http import HttpResponse
from app.forms import *

def signup(request):
    ECU=CustomUserMF()
    d={'ECU':ECU}
    if request.method=='POST' and request.FILES:
        UO=CustomUserMF(request.POST,request.FILES)
        if UO.is_valid():
            NUO=UO.save(commit=False)
            pw=UO.cleaned_data['password']
            NUO.set_password(pw)
            NUO.save()
            return HttpResponse("SignUP success")
        return HttpResponse("Invalid Data")
    return render(request,'signup.html',d)
