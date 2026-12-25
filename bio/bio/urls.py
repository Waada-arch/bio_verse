"""
URL configuration for bio project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/', views.index, name='index'),
    path('combine/', views.combine, name='combine'),
    path('create/<str:missing>/', views.create, name='create'),
    # path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('', views.login_view, name='login'),
    # path('logout/', views.logout_view, name='logout'),
    # path('profile/', views.profile, name='profile'),
    # path('simulator/', views.simulator, name='simulator'),
    # path('governance/', views.governance_dashboard, name='governance'),
    # path('create-ecosystem/', views.create_ecosystem, name='create_ecosystem'),
    # path('simulator/', views.simulator, name='simulator'),
    # path('vote/<int:proposal_id>/', views.vote_proposal, name='vote_proposal'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
