from django.shortcuts import render
from django.http import HttpResponse


# html='''
# <h1> salom mening ismim Muhammadsodiq </h1>


# <a href ='https://t.me/nom0n0v'>men haqimda</a

# '''


# def mevalar_page(request):
#     return HttpResponse(html)


def html(request):
    return render(request,"index.html")

# def mevalar(request):
#     return render(request,'mevalar.html')

