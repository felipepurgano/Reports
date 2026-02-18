from django.urls import path
from . import views

app_name = 'connections'

urlpatterns = [
    path('connections/', views.connections_list, name='connections_list'),
    path('connections/create/', views.connection_create, name='connection_create'),
    path('connections/test/', views.test_connection, name='test_connection'),
    path('connections/<int:pk>/edit/', views.connection_edit, name='connection_edit'),
    path('connections/<int:pk>/delete/', views.connection_delete, name='connection_delete'),
]
