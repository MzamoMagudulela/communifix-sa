from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('report/', views.report_issue, name='report_issue'),
    path('status/', views.check_status, name='check_status'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('update_status/<int:issue_id>/', views.update_status, name='update_status'),
    path('issue/<int:issue_id>/', views.issue_detail, name='issue_detail'),
]
