from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.home_view, name='home'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('upload-garden/', views.upload_garden_view, name='upload_garden'),
    path('analyze-garden/<int:pk>/', views.analyze_garden_view, name='analyze_garden'),
    path('garden-layout/<int:pk>/', views.layout_recommendation_view, name='layout_recommendation'),
    path('flower-recommendations/', views.flower_recommendation_view, name='flower_recommendations'),
    path('leaf-diagnosis/', views.upload_leaf_view, name='upload_leaf'),
    path('leaf-results/<int:pk>/', views.leaf_analysis_results_view, name='leaf_results'),
    path('plant-monitor/', views.plant_monitor_view, name='plant_monitor'),
    path('monitor-results/<int:pk>/', views.monitor_results_view, name='monitor_results'),
    path('garden-budget/<int:pk>/', views.garden_budget_view, name='garden_budget'),
    path('notifications/read/<int:pk>/', views.mark_notification_read_view, name='mark_notification_read'),
    path('admin-dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('admin-users/', views.admin_users_view, name='admin_users'),
    path('admin-users/toggle-status/<int:pk>/', views.toggle_user_status_view, name='toggle_user_status'),
    path('admin-garden-requests/', views.admin_garden_requests_view, name='admin_garden_requests'),
    path('admin-layouts/', views.admin_layouts_view, name='admin_layouts'),
    path('admin-analytics/', views.admin_analytics_view, name='admin_analytics'),
]
