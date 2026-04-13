"""
URL configuration for bibio_numerique project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# biblio_numerique/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from gestion.views import AuteurViewSet, LivreViewSet, EmpruntViewSet
from gestion import views as gestion_views
from django.views.generic import RedirectView

# AUTH (Django built-in)
from django.contrib.auth import views as auth_views

router = routers.DefaultRouter()
router.register(r'auteurs', AuteurViewSet)
router.register(r'livres', LivreViewSet)
router.register(r'emprunts', EmpruntViewSet)

urlpatterns = [
    # =========================
    # ADMIN
    # =========================
    path('admin/', admin.site.urls),

    # =========================
    # TP3 (function API)
    # =========================
    path('api/', include('gestion.urls')),

    # =========================
    # TP4 (DRF API)
    # =========================
    path('api2/', include(router.urls)),

    # =========================
    # TP5 (HTML pages)
    # =========================
    path('', RedirectView.as_view(url='/auteurs/', permanent=False)),

    path('auteurs/', gestion_views.auteurs_page),
    path('livres/', gestion_views.livres_page),
    path('emprunts/', gestion_views.emprunts_page),

    # =========================
    # TP6 AUTHENTICATION
    # =========================

    # LOGIN
    path('login/', auth_views.LoginView.as_view(
        template_name='registration/login.html'
    ), name='login'),

    # LOGOUT
    path('logout/', auth_views.LogoutView.as_view(
        next_page='login'
    ), name='logout'),
]