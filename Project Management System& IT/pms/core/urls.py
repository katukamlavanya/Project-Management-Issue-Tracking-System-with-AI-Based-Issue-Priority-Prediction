from django.urls import path
from . import views


urlpatterns = [

    # =========================================================
    # PUBLIC PAGES
    # =========================================================

    path(
        '',
        views.home_view,
        name='home'
    ),

    path(
        'aboutus/',
        views.aboutus_view,
        name='aboutus'
    ),

    path(
        'contactus/',
        views.contactus_view,
        name='contactus'
    ),

    path(
        'signup/',
        views.signup_view,
        name='signup'
    ),

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    path(
        'forgot-password/',
        views.forgot_password,
        name='forgot_password'
    ),


    # =========================================================
    # DASHBOARDS
    # =========================================================

    path(
        'dashboard/',
        views.dashboard_view,
        name='dashboard'
    ),

    path(
        'dashboard/admin/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),

    path(
        'dashboard/pm/',
        views.pm_dashboard,
        name='pm_dashboard'
    ),

    path(
        'dashboard/developer/',
        views.developer_dashboard,
        name='developer_dashboard'
    ),

    path(
        'dashboard/tester/',
        views.tester_dashboard,
        name='tester_dashboard'
    ),

    path(
        'dashboard/client/',
        views.client_dashboard,
        name='client_dashboard'
    ),


    # =========================================================
    # PROJECTS
    # =========================================================

    path(
        'projects/',
        views.projects_view,
        name='projects'
    ),

    path(
        'projects/add/',
        views.project_form_view,
        name='project_add'
    ),

    path(
        'projects/<int:project_id>/',
        views.project_detail_view,
        name='project_detail'
    ),

    path(
    'projects/<int:project_id>/edit/',
    views.project_form_view,
    name='project_edit'
    ),
    

    path(
        'projects/<int:project_id>/delete/',
        views.delete_project,
        name='project_delete'
    ),
    path(
    'get-project-tasks/',
    views.get_project_tasks,
    name='get_project_tasks'
),

    # =========================================================
    # TASKS
    # =========================================================

    path(
        'tasks/',
        views.tasks_view,
        name='tasks'
    ),

    path(
        'tasks/add/',
        views.task_form_view,
        name='task_add'
    ),

    path(
        'tasks/<int:pk>/',
        views.task_detail_view,
        name='task_detail'
    ),

    path(
        'tasks/<int:pk>/edit/',
        views.task_form_view,
        name='task_edit'
    ),
    
    path(
    "projects/<int:project_id>/tasks/create/",
    views.task_create_view,
    name="task_create",
    ),

    path(
        'bugs/',
        views.bug_issue_queue,
        name='bug_issue_queue'
    ),

    path(
        'tasks/<int:task_id>/status/',
        views.task_status_update,
        name='task_status_update'
    ),

    path(
        'tasks/<int:task_id>/qa-status/',
        views.tester_task_status_update,
        name='tester_task_status_update'
    ),
    
    
    path(
        'get-project-team-members/',
        views.get_project_team_members,
        name='get_project_team_members'
    ),


    # =========================================================
    # USERS / TEAM
    # =========================================================

    path(
        'users/',
        views.users_view,
        name='users'
    ),

    path(
        'users/<int:pk>/edit/',
        views.user_edit_view,
        name='user_edit'
    ),

    path(
        'users/<int:pk>/delete/',
        views.user_delete_view,
        name='user_delete'
    ),


    # =========================================================
    # ACTIVITY
    # =========================================================

    path(
        'activity/',
        views.activity_view,
        name='activity'
    ),


    # =========================================================
    # NOTIFICATIONS
    # =========================================================

    path(
        'notifications/',
        views.notifications_view,
        name='notifications'
    ),


    path(
        'notifications/<int:notification_id>/read/',
        views.mark_notification_read,
        name='mark_notification_read'
    ),

    path(
        'notifications/read-all/',
        views.mark_all_notifications_read,
        name='mark_all_notifications_read'
    ),


    # =========================================================
    # REPORTS & ANALYTICS
    # =========================================================

    path(
        'reports/',
        views.reports_view,
        name='reports'
    ),


    # =========================================================
    # INDIVIDUAL REPORTS
    # =========================================================

    # ---------------------------------------------------------
    # Project Overview
    # ---------------------------------------------------------

    path(
        'reports/projects/',
        views.project_report_view,
        name='project_report'
    ),


    # ---------------------------------------------------------
    # Task Performance
    # ---------------------------------------------------------

    path(
        'reports/tasks/',
        views.task_report_view,
        name='task_report'
    ),


    # ---------------------------------------------------------
    # Team Performance
    # ---------------------------------------------------------

    path(
        'reports/team/',
        views.team_report_view,
        name='team_report'
    ),


    # ---------------------------------------------------------
    # Issues & Bugs
    # ---------------------------------------------------------

    path(
        'reports/issues/',
        views.unresolved_issues_view,
        name='unresolved_issues'
    ),


    # ---------------------------------------------------------
    # Deadline Report
    # ---------------------------------------------------------

    path(
        'reports/deadlines/',
        views.deadline_report_view,
        name='deadline_report'
    ),


    # ---------------------------------------------------------
    # Team Activity
    # ---------------------------------------------------------

    path(
        'reports/activity/',
        views.activity_report_view,
        name='activity_report'
    ),


    # =========================================================
    # REPORT EXPORTS
    # =========================================================

    # ---------------------------------------------------------
    # Tasks → CSV
    # ---------------------------------------------------------

    path(
        'reports/export/tasks/',
        views.export_tasks_csv,
        name='export_tasks_csv'
    ),


    # ---------------------------------------------------------
    # Projects → PDF
    # ---------------------------------------------------------

    path(
        'reports/export/projects/',
        views.export_projects_pdf,
        name='export_projects_pdf'
    ),
    
    #report bug
    path(
    'report-bug/',
    views.report_bug,
    name='report_bug'
),
]