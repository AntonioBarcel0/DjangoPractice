from django.contrib import admin
from django.urls import path


from hospitalapp import views


urlpatterns = [
    path("index", views.index, name="index"),
    path("process_form", views.process_form, name="process_form"),
    path("form", views.form, name="form")
]
