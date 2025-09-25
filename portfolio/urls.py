from django.urls import path
from .views import ProjectListView, ProjectDetailView

urlpatterns = [
    path('', ProjectListView.as_view(), name='home'),
    path('project/<slug:slug>/', ProjectDetailView.as_view(), name='project_detail'),
]
