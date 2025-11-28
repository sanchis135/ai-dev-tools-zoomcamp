from django.urls import path
from . import views

urlpatterns = [
    path("", views.hw_list, name="hw_list"),
    path("create/", views.hw_create, name="hw_create"),
    path("<int:pk>/edit/", views.hw_update, name="hw_update"),
    path("<int:pk>/delete/", views.hw_delete, name="hw_delete"),
    path("<int:pk>/toggle/", views.hw_toggle_complete, name="hw_toggle"),
]
