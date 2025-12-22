from django.urls import path
from . import views

urlpatterns = [
    path('', views.character_list, name='character_list'),
    path('character/<int:char_id>/', views.character_detail, name='character_detail'),
    path('starship/<int:ship_id>/', views.starship_detail, name='starship_detail'),
]