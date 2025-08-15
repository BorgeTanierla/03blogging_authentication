from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('list/', views.list_view, name='list'),
    path('create/', views.create_view, name='create'),
    path('detail/<int:id>/', views.detail_view, name='detail'),
    path('detail/<int:id>/update/', views.update_view, name='update'),
    path('detail<int:id>/delete/', views.delete_view, name='delete')
]
