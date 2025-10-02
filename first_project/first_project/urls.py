from django.contrib import admin
from django.urls import path,include
from name_app import views

app_name = "name_app"

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('name_app/', include('name_app.urls')),
    path("admin/", admin.site.urls),
    ]