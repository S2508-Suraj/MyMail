from django.urls import path
from . import views

urlpatterns=[
    path('index/',views.index),
    path('home/',views.index),
    path('',views.index),
    path('login/',views.login),
    path('contact/',views.contact),
    path('signup/',views.signup),
    path('policy/',views.policy),
    path('gallery/',views.gallery),
    path('mymail/',views.mymail),
    path('logout/',views.logout),
    path('message/',views.messagedetail),
    path('sent/',views.sent),
    path('starred/',views.starred),
    path('deletemail/',views.deletemail),
    path('bin/',views.bin),
]