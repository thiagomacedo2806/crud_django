"""
URL configuration for sistema project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.contrib import admin
from django.urls import path
from app import views as views_app
from cadastro import views as views_cadastro
from login import views as views_login
from painel import views as views_painel


urlpatterns = [
    path('admin/', admin.site.urls),
     path('', views_app.app, name='app'),
     path('app/', views_app.app, name='app'),
     path('cadastro/', views_cadastro.cadastro, name='cadastro'),
     path('login/', views_login.views_login, name='login'),
     path('painel/', views_painel.painel, name='painel'),
     path('logout/', views_login.logout_view, name='logout'),
]

