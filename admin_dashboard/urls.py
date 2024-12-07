from django.urls import path
from .views import other_views, branch_views , service_views

app_name = 'admin_app'

urlpatterns = [
  path('', other_views.dashboard, name='dashboard'),

  # Branches management
  path('branches/', branch_views.branches, name='branches'),
  path('branchs/<slug:slug>/', branch_views.manage_branch, name='manage_branch'),
  path('api/branches/', branch_views.branch_list, name='branch_list'),
  path('api/branch/create-update/', branch_views.create_update_branch, name='create_update_branch'),
  path('api/branch/delete/', branch_views.delete_branch, name='delete_branch'),
  path('api/branch-metrics/<uuid:branch_id>/', branch_views.get_branch_metrics, name='get_branch_metrics'),

  # base Services management
  path('services/', service_views.services, name='services'),
  path('api/services/', service_views.service_list, name='service_list'),
  path('api/service/create-update/', service_views.create_update_service, name='create_update_service'),
  path('api/service/delete/', service_views.delete_base_service, name='delete_base_service'),

  # branch services
  path('api/services/branch-not-have/<uuid:branch_id>/', service_views.get_unassociated_services_for_branch, name='get_unassociated_services_for_branch'),
  path('api/branch/services/<uuid:branch_id>/', service_views.get_branch_services, name='get_branch_services'),
  path('api/branch-services/add/', service_views.add_branch_services, name='add_branch_services'),
  path('api/branch-services/remove/', service_views.remove_branch_services, name='remove_branch_services'),
  path('api/branch-service/delete/', service_views.delete_branch_service, name='delete_branch_service'),
  path('api/branch-service/edit/<uuid:branch_id>/', service_views.edit_branch_service, name='edit_branch_service'),


    # Service URLs
    # path('services/', views.service_list, name='service_list'),
    # path('services/<int:pk>/', views.service_detail, name='service_detail'),
    # path('services/create/', views.service_create, name='service_create'),
    # path('services/<int:pk>/update/', views.service_update, name='service_update'),
    # path('services/<int:pk>/delete/', views.service_delete, name='service_delete'),

    # # BranchService URLs
    # path('branchservices/', views.branchservice_list, name='branchservice_list'),
    # path('branchservices/<int:pk>/', views.branchservice_detail, name='branchservice_detail'),
    # path('branchservices/create/', views.branchservice_create, name='branchservice_create'),
    # path('branchservices/<int:pk>/update/', views.branchservice_update, name='branchservice_update'),
    # path('branchservices/<int:pk>/delete/', views.branchservice_delete, name='branchservice_delete'),





# from below here is not implemented yet

    # Manage Customers
  path('users/customers/', other_views.manage_customers, name='manage_customers'),
  
  # Manage Managers
  path('users/managers/', other_views.manage_managers, name='manage_managers'),

  # Manage Stylists
  path('users/stylists/', other_views.manage_stylists, name='manage_stylists'),

  path('api/users/', other_views.get_users_by_role, name='get_users_by_role'),
  path('api/delete-user/', other_views.delete_user, name='delete_user'),

  # yet to be implemented

  # Add/Edit/Delete Users
  path('users/add/', other_views.add_user, name='add_user'),
  path('users/edit/<int:user_id>/', other_views.edit_user, name='edit_user'),
  
  path('appointments/', other_views.appointments, name='appointments'),
  path('leave-management/', other_views.leave_management, name='leave_management'),
  path('payroll/settings/', other_views.payroll_settings, name='payroll_settings'),
  path('payroll/reports/', other_views.payroll_reports, name='payroll_reports'),
  path('payroll/generate-payslips/', other_views.generate_payslips, name='generate_payslips'),
  path('reports/appointments/', other_views.appointment_reports, name='appointment_reports'),
  path('reports/earnings/', other_views.earnings_reports, name='earnings_reports'),
  path('reports/staff-performance/', other_views.staff_performance, name='staff_performance'),
  path('settings/', other_views.settings, name='settings'),
    
]
