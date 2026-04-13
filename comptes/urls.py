from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),   # ✅ FIXED
    path('logout/', views.logout_view, name='logout')
]