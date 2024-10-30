from django.urls import path
from . import views

app_name ='cars4you'

urlpatterns = [
    path('',views.prioinput, name="input"),
    path('result/',views.resultlist, name="result")
]
