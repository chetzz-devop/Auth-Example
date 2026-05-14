from django.urls import path
from . import views
urlpatterns = [
    path('', views.task, name='task'),
    path('detals/<int:id>/', views.detail_task, name='detail_task'),
    path('add/', views.add_task, name='add_task'),
    path('del//<int:id>/', views.delete_task, name='delete_task'),

]
