"""
URL configuration for server project.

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
from django.contrib import admin
from django.urls import path
from accounts.views import *
from vacancy.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", home, name="home"),

    path("vacancy/<int:vacancy_id>/", vacancy_detail, name="vacancy_detail"),
    path("vacancy/<int:vacancy_id>/apply/", apply_vacancy, name="apply_vacancy"),

    path("my-vacancies/", my_vacancies, name="my_vacancies"),

    path("add/", add_vacancy, name="add_vacancy"),
    path("edit/<int:vacancy_id>/", edit_vacancy, name="edit_vacancy"),
    path("delete/<int:vacancy_id>/", delete_vacancy, name="delete_vacancy"),

    path("register/", register_view, name='register'),
    path("login/", login_view, name='login'),
    path("logout/", logout_view, name='logout')
] + static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
