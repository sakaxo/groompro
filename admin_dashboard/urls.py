from django.urls import path
from . import views

app_name = 'admin_app'

urlpatterns = [
     path('', views.dashboard, name='dashboard'),
    # path('users/', views.manage_users, name='users'),

      # Manage Customers
    path('users/customers/', views.manage_customers, name='manage_customers'),
    
    # Manage Managers
    path('users/managers/', views.manage_managers, name='manage_managers'),

    # Manage Stylists
    path('users/stylists/', views.manage_stylists, name='manage_stylists'),

    path('api/users/', views.get_users_by_role, name='get_users_by_role'),
    path('api/delete-user/', views.delete_user, name='delete_user'),

    # yet to be implemented

    # Add/Edit/Delete Users
    path('users/add/', views.add_user, name='add_user'),
    path('users/edit/<int:user_id>/', views.edit_user, name='edit_user'),
    
    # ========== working on this ==========
    path('branches/', views.branches, name='branches'),
    path('branch/manage/', views.manage_branch, name='manage_branch'),
    path('api/branches/', views.get_branches, name='get_branches'),
    path('api/branch/create-update/', views.create_update_branch, name='create_update_branch'),
    path('api/branch/delete/', views.delete_branch, name='delete_branch'),

    # ================= end =================
    path('services/', views.manage_services, name='services'),
    path('appointments/', views.appointments, name='appointments'),
    path('leave-management/', views.leave_management, name='leave_management'),
    path('payroll/settings/', views.payroll_settings, name='payroll_settings'),
    path('payroll/reports/', views.payroll_reports, name='payroll_reports'),
    path('payroll/generate-payslips/', views.generate_payslips, name='generate_payslips'),
    path('reports/appointments/', views.appointment_reports, name='appointment_reports'),
    path('reports/earnings/', views.earnings_reports, name='earnings_reports'),
    path('reports/staff-performance/', views.staff_performance, name='staff_performance'),
    path('settings/', views.settings, name='settings'),
    
]
