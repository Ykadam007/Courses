
from django.urls import path
from . import views
urlpatterns =[
    path('home/',views.home),
    path('add/',views.add),
    path('show/',views.show),
    path('update/<i>/',views.update),
    path('delete/<j>/',views.delete),
]