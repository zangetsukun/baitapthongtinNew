from django.urls import path
from name_app import views

app_name = "name_app"

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('browse/', views.BrowseView.as_view(), name='browse'),
    path('category/<int:pk>/', views.CategoryDetailsView.as_view(), name='category_details'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path("browse/", views.BrowseListView.as_view(), name="browse"),
    path('details/', views.GameDetailsView.as_view(), name='details'),
    path('streams/', views.GameListView.as_view(), name='streams'),
    path('streams/<int:pk>/', views.GameDetailView.as_view(), name='streams_detail'),
    path('streams/add/', views.GameCreateView.as_view(), name='streams_add'),
    path('streams/<int:pk>/edit/', views.GameUpdateView.as_view(), name='streams_edit'),
    path("streams/<int:pk>/update/", views.GameUpdateView.as_view(), name="streams_update"),  # ✨ thêm
    path("streams/<int:pk>/delete/", views.GameDeleteView.as_view(), name="streams_delete"),

]
