from django.contrib import admin
from django.urls import path
from myapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',homepage,name='homepage'),
    path('signup/',signuppage,name='signuppage'),
    path('',loginpage,name='loginpage'),
    path('logout/',logoutpage,name='logoutpage')
]
