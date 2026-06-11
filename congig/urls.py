
from django.contrib import admin
from django.urls import path
from mahsulotlar.views import html

urlpatterns = [
    path('admin/', admin.site.urls),
    path("html/",html),
]
