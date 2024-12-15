from django.urls import path
from .views import (
    other_views, branch_views , 
    service_views, staff_user_views, 
    stylist_views, manager_views
    )

app_name = 'admin_app'

urlpatterns = [
  path('', other_views.dashboard, name='dashboard'),

  # Branches management
  path('branches/', branch_views.branches, name='branches'),
  path('branches/<slug:slug>/', branch_views.manage_branch, name='manage_branch'),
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

  path('api/branch/<uuid:branch_id>/stylists/', stylist_views.get_branch_stylists, name='get_branch_stylists'),

  # Manage Stylists
  path('stylists/', stylist_views.stylists, name='stylists'),
  path('stylists/<uuid:stylist_id>/profile/', stylist_views.stylist_profile, name='stylist_profile'),
  path('api/stylists/', stylist_views.get_stylists, name='get_stylists'),
  path('api/stylist/add/', stylist_views.add_stylist, name='add_stylist'),
  path('api/stylist/delete/', stylist_views.delete_stylist, name='delete_stylist'),

  # Managers
  path('managers/', manager_views.managers, name='managers'),
  path('manager/add/', manager_views.add_manager, name='add_manager'),
  path('api/managers/', manager_views.get_managers, name='get_managers'),
  path('api/manager/delete/', manager_views.delete_manager, name='delete_manager'),
  path('api/branch/<uuid:branch_id>/managers/', manager_views.get_branch_managers, name='get_branch_managers'),
  path('managers/<uuid:manager_id>/profile/', manager_views.manager_profile, name='manager_profile'),


# user management
  path('staff-users/', staff_user_views.staff_users, name='staff_users'),
  path('get-users/', staff_user_views.get_users, name='get_users'),
  path('create-update-user/', staff_user_views.create_update_user, name='create_update_user'),
  path('user/delete/', staff_user_views.delete_user, name='delete_user'),



# from below here is not implemented yet

    # Manage Customers
  path('customers/', other_views.customers, name='customers'),
  
  
  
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
