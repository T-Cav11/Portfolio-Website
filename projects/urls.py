from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProjectListView.as_view(), name='project_list'),
    path('project/<slug:slug>/', views.ProjectDetailView.as_view(), name='project_detail'),
    path('category/<slug:slug>/', views.category_projects, name='category_projects'),
    path('about/', views.about_view, name='about'),
    path('project/<int:pk>', views.about_view, name='project_detail'),
]