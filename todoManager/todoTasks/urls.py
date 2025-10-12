from django.urls import path
from . import views

urlpatterns = [
    path("", views.homePage, name="home"),
    path("about", views.about, name="about"),
    path("contact", views.contact, name="contact"),
    path("create", views.create, name="create"),
    path("delete/<int:id>", views.delete, name="delete"),
    path("update/<int:id>", views.update, name="update")
]


