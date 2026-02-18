from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.reports_list, name='list'),
    path('<int:pk>/', views.report_view, name='view'),
    path('novo/', views.report_create, name='create'),
    path('<int:pk>/editar/', views.report_edit, name='edit'),
    path('<int:pk>/deletar/', views.report_delete, name='delete'),
    path('<int:pk>/exportar/', views.report_export, name='export'),
    path('<int:pk>/excel/', views.report_export_excel, name='export_excel'),
    path('<int:pk>/csv/', views.report_export_csv, name='export_csv'),
    path('test-sql/', views.test_sql, name='test_sql'),
]
