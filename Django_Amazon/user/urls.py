from .views import *
from django.urls import path, include

urlpatterns = [
    path('lightbulb/<int:id>/', LightBulbDetailViewset.as_view()),
    path('lightbulb/', LightBulbViewset.as_view()),
]