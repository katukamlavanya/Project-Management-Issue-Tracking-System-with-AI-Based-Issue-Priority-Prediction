# ============================================================
# IMPORTS
# ============================================================

import csv
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Notification

from reportlab.pdfgen import canvas

from .forms import (
    CommentFileForm,
    CustomSignUpForm,
    ProjectForm,
    TaskForm,
)

from .models import (
    ActivityReport,
    CommentFile,
    CustomUser,
    Notification,
    Project,
    Task,
)


# ============================================================
# GENERAL / STATIC PAGES
# ============================================================

def home_view(request):
    return render(request, "core/home.html")


def aboutus_view(request):
    return render(request, "core/aboutus.html")


def contactus_view(request):
    return render(request, "core/contactus.html")


# ============================================================
# AUTHENTICATION
# ============================================================

def signup_view(request):

    if request.method == "POST":

        form = CustomSignUpForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Account created successfully! Please log in."
            )

            return redirect("login")

    else:

        form = CustomSignUpForm()

    return render(
        request,
        "core/signup.html",
        {
            "form": form
        }
    )


def login_view(request):

    if request.method == "POST":

        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        if not email or not password:

            messages.error(
                request,
                "Please enter your email and password."
            )

            return render(
                request,
                "core/login.html"
            )

        user = authenticate(
            request,
            email=email,
            password=password
        )

        if user is not None:

            if hasattr(user, "status") and user.status != "Active":

                messages.error(
                    request,
                    "Your account is inactive. Please contact the administrator."
                )

                return render(
                    request,
                    "core/login.html"
                )

            login(request, user)

            if user.is_superuser or user.role == "Admin":
                return redirect("admin_dashboard")

            elif user.role == "Project Manager":
                return redirect("pm_dashboard")

            elif user.role == "Developer":
                return redirect("developer_dashboard")

            elif user.role == "Tester":
                return redirect("tester_dashboard")

            elif user.role == "Client":
                return redirect("client_dashboard")

            return redirect("dashboard")

        messages.error(
            request,
            "Invalid email or password."
        )

    return render(
        request,
        "core/login.html"
    )


def forgot_password(request):

    if request.method == "POST":

        email = request.POST.get(
            "email",
            ""
        ).strip()

        new_password = request.POST.get(
            "new_password",
            ""
        )

        confirm_password = request.POST.get(
            "confirm_password",
            ""
        )

        if not email or not new_password or not confirm_password:

            messages.error(
                request,
                "Please fill in all fields."
            )

            return redirect("forgot_password")

        if new_password != confirm_password:

            messages.error(
                request,
                "Passwords do not match."
            )

            return redirect("forgot_password")

        if len(new_password) < 8:

            messages.error(
                request,
                "Password must contain at least 8 characters."
            )

            return redirect("forgot_password")

        try:

            user = CustomUser.objects.get(
                email=email
            )

        except CustomUser.DoesNotExist:

            messages.error(
                request,
                "No account found with this email."
            )

            return redirect("forgot_password")

        user.set_password(new_password)

        user.save()

        messages.success(
            request,
            "Password reset successfully. You can now login."
        )

        return redirect("login")

    return render(
        request,
        "core/forgot_password.html"
    )


@login_required
def logout_view(request):

    logout(request)

    return redirect("login")


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def create_notification(
    recipient,
    message,
    notification_type="General",
    project=None,
    task=None,
    sender=None
):
    """
    Central notification helper.

    This function must stay OUTSIDE all view functions.
    """

    Notification.objects.create(
        recipient=recipient,
        message=message,
        sender=sender,
        notification_type=notification_type,
        project=project,
        task=task
    )


def is_admin(user):

    return (
        user.is_superuser
        or user.role == "Admin"
    )


def is_project_manager(user):

    return user.role == "Project Manager"


# ============================================================
# MAIN DASHBOARD REDIRECT
# ============================================================

@login_required
def dashboard_view(request):

    user = request.user

    if user.is_superuser or user.role == "Admin":

        return redirect("admin_dashboard")

    if user.role == "Project Manager":

        return redirect("pm_dashboard")

    if user.role == "Developer":

        return redirect("developer_dashboard")

    if user.role == "Tester":

        return redirect("tester_dashboard")

    if user.role == "Client":

        return redirect("client_dashboard")

    messages.error(
        request,
        "Your account does not have a valid role."
    )

    return redirect("login")


# ============================================================
# ADMIN DASHBOARD
# ============================================================

@login_required
def admin_dashboard(request):

    if not is_admin(request.user):

        messages.error(
            request,
            "Only administrators can access this dashboard."
        )

        return redirect("dashboard")

    total_users = CustomUser.objects.count()

    total_projects = Project.objects.count()

    total_tasks = Task.objects.count()

    completed_tasks = Task.objects.filter(
        status="Completed"
    ).count()

    active_users = CustomUser.objects.filter(
        status="Active"
    ).count()

    active_projects = Project.objects.exclude(
        status__in=[
            "Completed",
            "Cancelled"
        ]
    ).count()

    context = {

        "total_users": total_users,

        "active_users": active_users,

        "total_projects": total_projects,

        "active_projects": active_projects,

        "total_tasks": total_tasks,

        "completed_tasks": completed_tasks,
    }

    return render(
        request,
        "core/admin_dashboard.html",
        context
    )


# ============================================================
# PROJECT MANAGER DASHBOARD
# ============================================================

@login_required
def pm_dashboard(request):

    if not is_project_manager(request.user):

        messages.error(
            request,
            "Only Project Managers can access this dashboard."
        )

        return redirect("dashboard")

    projects = Project.objects.all()

    active_projects = projects.exclude(
        status__in=[
            "Completed",
            "Cancelled"
        ]
    ).count()

    open_tasks = Task.objects.filter(
        status__in=[
            "To Do",
            "Open",
            "In Progress",
            "Pending"
        ]
    ).count()

    completed_tasks = Task.objects.filter(
        status="Completed"
    ).count()

    context = {

        "projects": projects,

        "active_projects": active_projects,

        "open_tasks": open_tasks,

        "completed_tasks": completed_tasks,
    }

    return render(
        request,
        "core/pm_dashboard.html",
        context
    )

@login_required
def developer_dashboard(request):

    user = request.user

    # ============================================================
    # MY ASSIGNED TASKS
    # ============================================================

    tasks = Task.objects.filter(
        assigned_to=user
    ).select_related(
        "project"
    ).order_by("-created_at")


    # ============================================================
    # QA RETURNED TASKS
    # ============================================================

    qa_returned_tasks = Task.objects.filter(
        assigned_to=user,
        status="In Progress",
        activityreport__action="QA Returned for Fixes"
    ).distinct().select_related(
        "project"
    ).order_by("-updated_at")


    # ============================================================
    # BUGS / ISSUES ASSIGNED TO THIS DEVELOPER
    # ============================================================

    developer_issues = Task.objects.filter(
        task_type="Issue",
        assigned_to=user
    ).select_related(
        "project",
        "reported_by",
        "assigned_to",
        "assigned_tester"
    ).order_by("-created_at")


    # ============================================================
    # STATISTICS
    # ============================================================

    total_tasks = tasks.count()

    active_tasks = tasks.filter(
        status="In Progress"
    ).count()

    review_tasks = tasks.filter(
        status="In Review"
    ).count()

    completed_tasks = tasks.filter(
        status="Completed"
    ).count()


    # ============================================================
    # CONTEXT
    # ============================================================

    context = {
        "tasks": tasks,

        "total_tasks": total_tasks,
        "active_tasks": active_tasks,
        "review_tasks": review_tasks,
        "completed_tasks": completed_tasks,

        "qa_returned_tasks": qa_returned_tasks,
        "qa_returned_count": qa_returned_tasks.count(),

        # IMPORTANT
        "developer_issues": developer_issues,
        "developer_issues_count": developer_issues.count(),
    }


    return render(
        request,
        "core/developer_dashboard.html",
        context
    )

# ============================================================
# TESTER DASHBOARD
# ============================================================

@login_required
def tester_dashboard(request):

    if request.user.role != "Tester":

        messages.error(
            request,
            "Only Testers can access the Tester Dashboard."
        )

        return redirect("dashboard")

    tester = request.user

    # ========================================================
    # TASKS ASSIGNED TO THIS TESTER
    # ========================================================

    assigned_tasks = Task.objects.filter(
        assigned_tester=tester
    ).select_related(
        "project",
        "assigned_to",
        "assigned_tester",
        "reported_by"
    ).order_by(
        "-updated_at"
    )

    # ========================================================
    # TASKS WAITING FOR QA
    # ========================================================

    pending_tests = assigned_tasks.filter(
        status="In Review"
    )

    # ========================================================
    # ALL NOTIFICATIONS
    # ========================================================

    notifications = Notification.objects.filter(
        recipient=tester
    ).select_related(
        "sender",
        "project",
        "task"
    ).order_by(
        "-created_at"
    )[:20]

    unread_notifications_count = Notification.objects.filter(
        recipient=tester,
        is_read=False
    ).count()

    # ========================================================
    # ISSUES ASSIGNED TO THIS TESTER
    # ========================================================

    recent_bugs = Task.objects.filter(
        task_type="Issue",
        assigned_tester=tester
    ).select_related(
        "project",
        "assigned_to",
        "assigned_tester",
        "reported_by"
    ).order_by(
        "-updated_at"
    )[:10]

    # ========================================================
    # OPEN ISSUES
    # ========================================================

    open_bugs = Task.objects.filter(
        task_type="Issue",
        assigned_tester=tester
    ).exclude(
        status="Completed"
    ).count()

    # ========================================================
    # FAILED TESTS
    # ========================================================

    failed_tests = assigned_tasks.filter(
        qa_status="Fixes Required"
    ).count()

    # ========================================================
    # PASSED TESTS
    # ========================================================

    passed_tests = assigned_tasks.filter(
        status="Completed"
    ).count()

    # ========================================================
    # BLOCKED TESTS
    # ========================================================

    blocked_tests = assigned_tasks.filter(
        status="Blocked"
    ).count()

    # ========================================================
    # TEST COMPLETION
    # ========================================================

    total_tested = (
        passed_tests
        + failed_tests
        + blocked_tests
    )

    if total_tested > 0:

        test_completion = round(
            (passed_tests / total_tested) * 100
        )

    else:

        test_completion = 0

    # ========================================================
    # CONTEXT
    # ========================================================

    context = {

        "assigned_tasks": assigned_tasks,
        "assigned_tasks_count": assigned_tasks.count(),

        "review_tasks": pending_tests,
        "review_tasks_count": pending_tests.count(),

        "qa_returned_tasks": assigned_tasks.filter(
            status="In Progress",
            task_type="Issue"
        ),

        "recent_bugs": recent_bugs,
        "open_bugs": open_bugs,

        "notifications": notifications,

        "pending_tests": pending_tests.count(),

        "failed_tests": failed_tests,

        "passed_tests": passed_tests,

        "blocked_tests": blocked_tests,

        "test_completion": test_completion,

        "unread_notifications_count":
            unread_notifications_count,
    }

    return render(
        request,
        "core/tester_dashboard.html",
        context
    )
# ============================================================
# CLIENT DASHBOARD
# ============================================================

@login_required
def client_dashboard(request):

    if request.user.role != "Client":

        messages.error(
            request,
            "Only Clients can access the Client Dashboard."
        )

        return redirect("dashboard")

    client = request.user

    client_projects = Project.objects.filter(
        client=client
    ).select_related(
        "client",
        "created_by"
    ).prefetch_related(
        "team_members"
    )

    active_projects = client_projects.exclude(
        status__in=[
            "Completed",
            "Cancelled"
        ]
    ).count()

    total_tasks = Task.objects.filter(
        project__in=client_projects
    ).count()

    completed_tasks = Task.objects.filter(
        project__in=client_projects,
        status="Completed"
    ).count()

    if total_tasks > 0:

        completion_percentage = round(
            (completed_tasks / total_tasks) * 100
        )

    else:

        completion_percentage = 0

    context = {

        "active_projects": active_projects,

        "completion_percentage": completion_percentage,

        "client_projects": client_projects,

        "total_tasks": total_tasks,

        "completed_tasks": completed_tasks,
        

    }

    return render(
        request,
        "core/client_dashboard.html",
        context
    )


# ============================================================
# REPORTS DASHBOARD
# ============================================================

@login_required
def reports_dashboard(request):

    if not is_admin(request.user) and not is_project_manager(request.user):

        messages.error(
            request,
            "You do not have permission to access reports."
        )

        return redirect("dashboard")

    today = timezone.localdate()

    total_projects = Project.objects.count()

    active_projects = Project.objects.filter(
        status="Active"
    ).count()

    completed_projects = Project.objects.filter(
        status="Completed"
    ).count()

    planning_projects = Project.objects.filter(
        status="Planning"
    ).count()

    overdue_projects = Project.objects.filter(
        deadline__lt=today
    ).exclude(
        status__in=[
            "Completed",
            "Cancelled"
        ]
    ).count()

    total_tasks = Task.objects.count()

    todo_tasks = Task.objects.filter(
        status="To Do"
    ).count()

    in_progress_tasks = Task.objects.filter(
        status="In Progress"
    ).count()

    review_tasks = Task.objects.filter(
        status="In Review"
    ).count()

    completed_tasks = Task.objects.filter(
        status="Completed"
    ).count()

    overdue_tasks = Task.objects.filter(
        due_date__lt=today
    ).exclude(
        status="Completed"
    ).count()

    if total_tasks:

        completion_rate = round(
            (completed_tasks / total_tasks) * 100
        )

    else:

        completion_rate = 0

    developers = CustomUser.objects.filter(
        role="Developer",
        is_active=True
    )

    testers = CustomUser.objects.filter(
        role="Tester",
        is_active=True
    )

    team_performance = []

    for user in list(developers) + list(testers):

        assigned_tasks = Task.objects.filter(
            assigned_to=user
        ).count()

        completed = Task.objects.filter(
            assigned_to=user,
            status="Completed"
        ).count()

        pending = Task.objects.filter(
            assigned_to=user
        ).exclude(
            status="Completed"
        ).count()

        in_review = Task.objects.filter(
            assigned_to=user,
            status="In Review"
        ).count()

        completion_percentage = (
            round(
                (completed / assigned_tasks) * 100
            )
            if assigned_tasks
            else 0
        )

        team_performance.append({

            "user": user,

            "assigned": assigned_tasks,

            "completed": completed,

            "pending": pending,

            "in_review": in_review,

            "completion_percentage": completion_percentage,
        })

    total_issues = Task.objects.filter(
        task_type="Issue"
    ).count()

    unresolved_issues = Task.objects.filter(
        task_type="Issue"
    ).exclude(
        status="Completed"
    ).count()

    resolved_issues = Task.objects.filter(
        task_type="Issue",
        status="Completed"
    ).count()

    critical_issues = Task.objects.filter(
        task_type="Issue",
        severity="Critical"
    ).exclude(
        status="Completed"
    ).count()

    high_issues = Task.objects.filter(
        task_type="Issue",
        severity="High"
    ).exclude(
        status="Completed"
    ).count()

    overdue_task_list = Task.objects.filter(
        due_date__lt=today
    ).exclude(
        status="Completed"
    ).select_related(
        "project",
        "assigned_to"
    ).order_by(
        "due_date"
    )[:10]

    upcoming_tasks = Task.objects.filter(
        due_date__gte=today
    ).exclude(
        status="Completed"
    ).select_related(
        "project",
        "assigned_to"
    ).order_by(
        "due_date"
    )[:10]

    recent_activity = ActivityReport.objects.select_related(
        "user",
        "project",
        "task"
    ).order_by(
        "-generated_at"
    )[:10]

    context = {

        "total_projects": total_projects,
        "active_projects": active_projects,
        "completed_projects": completed_projects,
        "planning_projects": planning_projects,
        "overdue_projects": overdue_projects,

        "total_tasks": total_tasks,
        "todo_tasks": todo_tasks,
        "in_progress_tasks": in_progress_tasks,
        "review_tasks": review_tasks,
        "completed_tasks": completed_tasks,
        "overdue_tasks": overdue_tasks,
        "completion_rate": completion_rate,

        "team_performance": team_performance,

        "total_issues": total_issues,
        "unresolved_issues": unresolved_issues,
        "resolved_issues": resolved_issues,
        "critical_issues": critical_issues,
        "high_issues": high_issues,

        "overdue_task_list": overdue_task_list,
        "upcoming_tasks": upcoming_tasks,

        "recent_activity": recent_activity,
    }

    return render(
        request,
        "core/reports.html",
        context
    )


# ============================================================
# PROJECTS
# ============================================================

@login_required
def projects_view(request):

    if request.user.role == "Client":

        projects = Project.objects.filter(
            client=request.user
        )

    elif request.user.role in ["Developer", "Tester"]:

        projects = Project.objects.filter(
            team_members=request.user
        ).distinct()

    else:

        projects = Project.objects.all()

    projects = projects.select_related(
        "client",
        "created_by"
    ).prefetch_related(
        "team_members"
    ).order_by(
        "-project_id"
    )

    active_projects = projects.exclude(
        status__in=[
            "Completed",
            "Cancelled"
        ]
    ).count()

    today = timezone.localdate()

    upcoming_deadlines = projects.filter(
        deadline__gte=today
    ).exclude(
        status__in=[
            "Completed",
            "Cancelled"
        ]
    ).count()

    return render(
        request,
        "core/projects.html",
        {
            "projects": projects,
            "active_projects": active_projects,
            "upcoming_deadlines": upcoming_deadlines,
        }
    )
    
@login_required
def get_project_tasks(request):

    project_id = request.GET.get('project_id')

    if not project_id:
        return JsonResponse({'tasks': []})

    # Make sure this project belongs to the logged-in tester
    project = get_object_or_404(
        Project,
        project_id=project_id,
        team_members=request.user
    )

    tasks = Task.objects.filter(
        project=project
    ).order_by('title')

    data = []

    for task in tasks:
        data.append({
            'task_id': task.task_id,
            'title': task.title,
        })

    return JsonResponse({
        'tasks': data
    })

# ============================================================
# PROJECT TEAM MEMBERS AJAX
# ============================================================

@login_required
def get_project_team_members(request):

    project_id = request.GET.get("project_id")

    if not project_id:
        return JsonResponse({
            "members": []
        })

    project = get_object_or_404(
        Project,
        pk=project_id
    )

    members = project.team_members.filter(
        role__in=["Developer", "Tester"],
        status="Active"
    ).order_by("role", "email")

    data = []

    for member in members:

        data.append({
            "id": member.id,
            "name": (
                member.full_name
                or member.email
            ),
            "email": member.email,
            "role": member.role,
        })

    return JsonResponse({
        "members": data
    })

# ============================================================
# PROJECT CREATE / EDIT
# ============================================================

@login_required
def project_form_view(request, project_id=None):

    if request.user.role != "Project Manager":

        messages.error(
            request,
            "Only Project Managers can create or edit projects."
        )

        return redirect("projects")

    project = None

    if project_id:

        project = get_object_or_404(
            Project,
            project_id=project_id
        )

    if request.method == "POST":

        form = ProjectForm(
            request.POST,
            instance=project
        )

        if form.is_valid():

            project_obj = form.save(
                commit=False
            )

            if project is None:

                project_obj.created_by = request.user

            project_obj.save()

            form.save_m2m()

            if project:

                ActivityReport.objects.create(

                    user=request.user,

                    project=project_obj,

                    action="Project Updated",

                    details=(
                        f"{request.user.full_name or request.user.email} "
                        f'updated project "{project_obj.project_name}".'
                    ),

                    report_type="Project"
                )

                messages.success(
                    request,
                    (
                        f'Project "{project_obj.project_name}" '
                        "updated successfully."
                    )
                )

            else:

                ActivityReport.objects.create(

                    user=request.user,

                    project=project_obj,

                    action="Project Created",

                    details=(
                        f"{request.user.full_name or request.user.email} "
                        f'created project "{project_obj.project_name}".'
                    ),

                    report_type="Project"
                )

                messages.success(
                    request,
                    (
                        f'Project "{project_obj.project_name}" '
                        "created successfully."
                    )
                )

            return redirect(
                "project_detail",
                project_id=project_obj.project_id
            )

    else:

        form = ProjectForm(
            instance=project
        )

    context = {

        "form": form,

        "project": project,

        "is_edit": project is not None,
    }

    return render(
        request,
        "core/project_form.html",
        context
    )


# ============================================================
# PROJECT DETAIL
# ============================================================

@login_required
def project_detail_view(request, project_id):

    project = get_object_or_404(

        Project.objects.select_related(
            "created_by",
            "client"
        ).prefetch_related(
            "team_members"
        ),

        project_id=project_id
    )

    tasks = Task.objects.filter(
        project=project
    ).select_related(
        "assigned_to",
        "reported_by",
        "project"
    ).order_by(
        "-created_at"
    )

    activities = ActivityReport.objects.filter(
        project=project
    ).select_related(
        "user",
        "task",
        "project"
    ).order_by(
        "-generated_at"
    )

    total_tasks = tasks.count()

    total_issues = tasks.filter(
        task_type="Issue"
    ).count()

    normal_tasks = tasks.exclude(
        task_type="Issue"
    ).count()

    completed_tasks = tasks.filter(
        status="Completed"
    ).count()

    if total_tasks:

        progress = round(
            (completed_tasks / total_tasks) * 100
        )

    else:

        progress = 0

    context = {

        "project": project,

        "tasks": tasks,

        "activities": activities,

        "total_tasks": total_tasks,

        "total_issues": total_issues,

        "normal_tasks": normal_tasks,

        "completed_tasks": completed_tasks,

        "progress": progress,
        
        "project_id": project_id,
    }

    return render(
        request,
        "core/project_detail.html",
        context
    )


# ============================================================
# DELETE PROJECT
# ============================================================

@login_required
def delete_project(request, project_id):

    if request.user.role != "Project Manager":

        messages.error(
            request,
            "Only Project Managers can delete projects."
        )

        return redirect("projects")

    project = get_object_or_404(
        Project,
        project_id=project_id
    )

    if request.method != "POST":

        messages.error(
            request,
            "Invalid delete request."
        )

        return redirect(
            "project_detail",
            project_id=project.project_id
        )

    project_name = project.project_name

    project.delete()

    messages.success(
        request,
        (
            f'Project "{project_name}" and its related '
            "data were deleted successfully."
        )
    )

    return redirect("projects")


# ============================================================
# TASKS
# ============================================================
@login_required
def tasks_view(request):

    # ========================================================
    # ROLE-BASED TASK VISIBILITY
    # ========================================================

    if request.user.role == "Developer":

        tasks = Task.objects.filter(
            assigned_to=request.user
        )

    elif request.user.role == "Tester":

        # Tester can see:
        # - Tasks assigned directly to tester
        # - Tasks submitted by developers for QA

        tasks = Task.objects.filter(
            Q(assigned_to=request.user)
            | Q(status="In Review")
        ).distinct()

    elif request.user.role == "Client":

        tasks = Task.objects.filter(
            project__client=request.user
        )

    else:

        tasks = Task.objects.all()

    # ========================================================
    # OPTIMIZE QUERY
    # ========================================================

    tasks = tasks.select_related(
        "project",
        "assigned_to",
        "reported_by"
    ).order_by(
        "-created_at"
    )

    # ========================================================
    # SEARCH
    # ========================================================

    search_query = request.GET.get(
        "q",
        ""
    ).strip()

    if search_query:

        tasks = tasks.filter(

            Q(title__icontains=search_query)

            | Q(description__icontains=search_query)

            | Q(
                project__project_name__icontains=search_query
            )
        )

    # ========================================================
    # FILTERS
    # ========================================================

    selected_status = request.GET.get(
        "status",
        ""
    ).strip()

    selected_priority = request.GET.get(
        "priority",
        ""
    ).strip()

    selected_type = request.GET.get(
        "task_type",
        ""
    ).strip()

    if selected_status:

        tasks = tasks.filter(
            status=selected_status
        )

    if selected_priority:

        tasks = tasks.filter(
            priority=selected_priority
        )

    if selected_type:

        tasks = tasks.filter(
            task_type=selected_type
        )

    # ========================================================
    # STATISTICS
    # ========================================================

    total_tasks = tasks.count()

    open_tasks = tasks.filter(
        status__in=[
            "To Do",
            "Open",
            "Pending"
        ]
    ).count()

    in_progress_tasks = tasks.filter(
        status="In Progress"
    ).count()

    review_tasks = tasks.filter(
        status="In Review"
    ).count()

    completed_tasks = tasks.filter(
        status="Completed"
    ).count()

    issue_count = tasks.filter(
        task_type="Issue"
    ).count()

    # ========================================================
    # CONTEXT
    # ========================================================

    context = {

        "tasks": tasks,

        "total_tasks": total_tasks,

        "open_tasks": open_tasks,

        "in_progress_tasks": in_progress_tasks,

        "review_tasks": review_tasks,

        "completed_tasks": completed_tasks,

        "issue_count": issue_count,

        "search_query": search_query,

        "selected_status": selected_status,

        "selected_priority": selected_priority,

        "selected_type": selected_type,
    }

    return render(
        request,
        "core/tasks.html",
        context
    )


# ============================================================
# TASK DETAIL
# ============================================================

@login_required
def task_detail_view(request, pk):

    task = get_object_or_404(
        Task.objects.select_related(
            "project",
            "assigned_to",
            "reported_by"
        ),
        pk=pk
    )

    # --------------------------------------------------------
    # CLIENT ACCESS CONTROL
    # --------------------------------------------------------

    if request.user.role == "Client":

        if task.project.client != request.user:

            messages.error(
                request,
                "You do not have permission to view this task."
            )

            return redirect("tasks")

    # --------------------------------------------------------
    # COMMENTS
    # --------------------------------------------------------

    comments = CommentFile.objects.filter(
        task=task
    ).select_related(
        "user"
    ).order_by(
        "created_at"
    )

    # --------------------------------------------------------
    # ACTIVITIES
    # --------------------------------------------------------

    activities = ActivityReport.objects.filter(
        task=task
    ).select_related(
        "user"
    ).order_by(
        "-generated_at"
    )

    # --------------------------------------------------------
    # POST COMMENT / FILE
    # --------------------------------------------------------

    if request.method == "POST":

        form = CommentFileForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            comment_file = form.save(
                commit=False
            )

            comment_file.user = request.user

            comment_file.task = task

            uploaded_file = request.FILES.get(
                "file_path"
            )

            if uploaded_file:

                comment_file.file_name = (
                    uploaded_file.name
                )

                comment_file.file_type = (
                    uploaded_file.content_type
                )

            comment_file.save()

            if uploaded_file:

                details = (
                    f"{request.user.full_name or request.user.email} "
                    f'added a comment and uploaded "{uploaded_file.name}".'
                )

            else:

                details = (
                    f"{request.user.full_name or request.user.email} "
                    "added a comment."
                )

            ActivityReport.objects.create(

                user=request.user,

                project=task.project,

                task=task,

                action="Task Update Added",

                details=details,

                report_type="Task Update"
            )

            # ------------------------------------------------
            # Send notification to the assigned user
            # ------------------------------------------------

            if (
                task.assigned_to
                and task.assigned_to != request.user
            ):

                Notification.objects.create(

                    recipient=task.assigned_to,
                    sender=request.user,

                    message=(
                        f"{request.user.full_name or request.user.email} "
                        f'added an update to "{task.title}".'
                    ),

                    notification_type="Task Update",

                    project=task.project,

                    task=task
                )

            messages.success(
                request,
                "Task update added successfully."
            )

            return redirect(
                "task_detail",
                pk=task.pk
            )

    else:

        form = CommentFileForm()

    return render(
        request,
        "core/task_detail.html",
        {
            "task": task,

            "comments": comments,

            "activities": activities,

            "form": form,
        }
    )


# ============================================================
# TASK CREATE / EDIT
# ============================================================
@login_required
def task_create_view(request, project_id):

    if request.user.role != "Project Manager":
        messages.error(
            request,
            "Only Project Managers can create tasks."
        )
        return redirect(
            "project_detail",
            project_id=project_id
        )

    project = get_object_or_404(
        Project,
        project_id=project_id
    )

    if request.method == "POST":

        form = TaskForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            task = form.save(
                commit=False
            )

            task.project = project
            task.reported_by = request.user
            
            
    # --------------------------------------------------------
    # ASSIGN SELECTED DEVELOPER / TESTER
    # --------------------------------------------------------

            selected_developer_id = request.POST.get("assigned_to")

            if selected_developer_id:
                selected_developer = get_object_or_404(
                CustomUser,
                pk=selected_developer_id,
                role__in=["Developer", "Tester"],
                status="Active"
            )

                task.assigned_to = selected_developer

            else:
                task.assigned_to = None

            task.save()

            ActivityReport.objects.create(
                user=request.user,
                project=project,
                task=task,
                action="Task Created",
                details=(
                    f"{request.user.full_name or request.user.email} "
                    f'created task "{task.title}".'
                ),
                report_type="Task"
            )

            if (
                task.assigned_to
                and task.assigned_to != request.user
            ):

                create_notification(
                    recipient=task.assigned_to,
                    sender=request.user,
                    message=(
                        f"{request.user.full_name or request.user.email} "
                        f'assigned a new task "{task.title}" to you.'
                    ),
                    notification_type="Task Assignment",
                    project=project,
                    task=task
                )

            messages.success(
                request,
                f'Task "{task.title}" created successfully.'
            )

            return redirect(
                "project_detail",
                project_id=project_id
            )

    else:

        form = TaskForm()

    return render(
        request,
        "core/task_form.html",
        {
            "form": form,
            "project": project,
            "project_id": project_id,
            "is_edit": False,
        }
    )

@login_required
def task_form_view(request, pk=None):

    # --------------------------------------------------------
    # GET EXISTING TASK FOR EDIT
    # --------------------------------------------------------

    task = (
        get_object_or_404(Task, pk=pk)
        if pk
        else None
    )

    # --------------------------------------------------------
    # CLIENTS CANNOT CREATE / EDIT TASKS
    # --------------------------------------------------------

    if request.user.role == "Client":

        messages.error(
            request,
            "Clients cannot create or edit tasks."
        )

        return redirect("tasks")

    # --------------------------------------------------------
    # POST
    # --------------------------------------------------------

    if request.method == "POST":

        form = TaskForm(
            request.POST,
            instance=task
        )

        if form.is_valid():

            # True when creating a new task
            is_new = task is None

            # Save without committing first
            t = form.save(commit=False)

            # ------------------------------------------------
            # CREATED BY
            # ------------------------------------------------

            if is_new:
                t.reported_by = request.user

            # ------------------------------------------------
            # ASSIGNED USER
            # ------------------------------------------------

            selected_user_id = request.POST.get("assigned_to")

            if selected_user_id:

                selected_user = get_object_or_404(
                    CustomUser,
                    pk=selected_user_id,
                    role__in=["Developer", "Tester"],
                    status="Active"
                )

                # ------------------------------------------------
                # MAKE SURE USER BELONGS TO PROJECT
                # ------------------------------------------------

                if not t.project.team_members.filter(
                    pk=selected_user.pk
                ).exists():

                    messages.error(
                        request,
                        "Selected team member is not assigned to this project."
                    )

                    return redirect(
                        "task_form"
                    )

                # Save assigned developer/tester
                t.assigned_to = selected_user

            else:

                t.assigned_to = None

            # ------------------------------------------------
            # SAVE TASK
            # ------------------------------------------------

            t.save()

            # ------------------------------------------------
            # ACTIVITY LOG
            # ------------------------------------------------

            ActivityReport.objects.create(

                user=request.user,

                project=t.project,

                task=t,

                action=(
                    "Task Created"
                    if is_new
                    else "Task Updated"
                ),

                details=(
                    f"{request.user.full_name or request.user.email} "
                    f'{"created" if is_new else "updated"} '
                    f'task "{t.title}".'
                ),

                report_type="Task"
            )

            # ------------------------------------------------
            # NOTIFICATION
            # ------------------------------------------------

            if (
                t.assigned_to
                and t.assigned_to != request.user
            ):

                if is_new:

                    create_notification(

                        recipient=t.assigned_to,

                        sender=request.user,

                        message=(
                            f"{request.user.full_name or request.user.email} "
                            f'assigned a new task "{t.title}" to you.'
                        ),

                        notification_type="Task Assignment",

                        project=t.project,

                        task=t
                    )

                else:

                    create_notification(

                        recipient=t.assigned_to,

                        sender=request.user,

                        message=(
                            f"{request.user.full_name or request.user.email} "
                            f'updated task "{t.title}".'
                        ),

                        notification_type="Task Updated",

                        project=t.project,

                        task=t
                    )

            # ------------------------------------------------
            # SUCCESS MESSAGE
            # ------------------------------------------------

            messages.success(
                request,
                f'Task "{t.title}" saved successfully.'
            )

            return redirect("tasks")

        # ----------------------------------------------------
        # FORM INVALID
        # ----------------------------------------------------

        # Important:
        # Do NOT return None.
        # The form will be rendered below with errors.

    else:

        form = TaskForm(
            instance=task
        )

    # --------------------------------------------------------
    # RENDER FORM
    # --------------------------------------------------------

    context = {

        "form": form,

        "task": task,

        "is_edit": task is not None,

    }

    return render(
        request,
        "core/task_form.html",
        context
    )
# ============================================================
# DEVELOPER TASK STATUS UPDATE
# ============================================================

# ============================================================
# DEVELOPER TASK STATUS UPDATE
# ============================================================

@login_required
def task_status_update(request, task_id):

    if request.method != "POST":

        return redirect(
            "task_detail",
            pk=task_id
        )

    task = get_object_or_404(
        Task,
        task_id=task_id
    )

    # --------------------------------------------------------
    # ONLY DEVELOPERS
    # --------------------------------------------------------

    if request.user.role != "Developer":

        messages.error(
            request,
            "Only Developers can update development status."
        )

        return redirect(
            "task_detail",
            pk=task_id
        )

    # --------------------------------------------------------
    # ONLY ASSIGNED DEVELOPER
    # --------------------------------------------------------

    if task.assigned_to != request.user:

        messages.error(
            request,
            "You can only update tasks assigned to you."
        )

        return redirect(
            "task_detail",
            pk=task_id
        )

    # --------------------------------------------------------
    # GET NEW STATUS
    # --------------------------------------------------------

    new_status = request.POST.get(
        "status",
        ""
    ).strip()

    allowed_statuses = [
        "To Do",
        "In Progress",
        "In Review",
    ]

    if new_status not in allowed_statuses:

        messages.error(
            request,
            "Invalid development status."
        )

        return redirect(
            "task_detail",
            pk=task_id
        )

    old_status = task.status

    # --------------------------------------------------------
    # NO CHANGE
    # --------------------------------------------------------

    if old_status == new_status:

        messages.info(
            request,
            f'Task is already "{new_status}".'
        )

        return redirect(
            "task_detail",
            pk=task_id
        )

    # --------------------------------------------------------
    # UPDATE TASK STATUS
    # --------------------------------------------------------

    task.status = new_status

    task.save(
        update_fields=[
            "status",
            "updated_at"
        ]
    )

    # --------------------------------------------------------
    # ACTIVITY LOG
    # --------------------------------------------------------

    sender_name = (
        request.user.full_name
        or request.user.email
    )

    ActivityReport.objects.create(

        user=request.user,

        project=task.project,

        task=task,

        action="Task Status Updated",

        old_status=old_status,

        new_status=new_status,

        details=(
            f'{sender_name} changed "{task.title}" '
            f'from "{old_status}" to "{new_status}".'
        ),

        report_type="Task Status"
    )

# ========================================================
# SEND TO QA / TESTER
# ========================================================

    if new_status == "In Review":

    # ----------------------------------------------------
    # USE THE TESTER ALREADY ASSIGNED BY PM
    # ----------------------------------------------------

        tester = task.assigned_tester

    # ----------------------------------------------------
    # IF NO TESTER WAS ASSIGNED
    # ----------------------------------------------------

        if not tester:

            messages.error(
            request,
            "No tester has been assigned to this task."
        )

            return redirect(
            "task_detail",
            pk=task_id
        )

    # ----------------------------------------------------
    # NOTIFY ASSIGNED TESTER
    # ----------------------------------------------------

        create_notification(

            recipient=tester,

            sender=request.user,

            message=(
            f'{sender_name} sent '
            f'"{task.title}" for testing.'
        ),

            notification_type="Task Review",

            project=task.project,

            task=task
    )

        messages.success(
            request,
        (
            f'Task "{task.title}" was submitted for QA. '
            f'{tester.full_name or tester.email} was notified.'
        )
    )

    else:

        messages.success(
        request,
        f'Task "{task.title}" status updated to "{new_status}".'
    )
    return redirect(
        "task_detail",
        pk=task_id
    )


# ============================================================
# TESTER QA STATUS UPDATE
# ============================================================

@login_required
def tester_task_status_update(request, task_id):

    if request.method != "POST":
        return redirect(
            "task_detail",
            pk=task_id
        )

    task = get_object_or_404(
        Task.objects.select_related(
            "project",
            "assigned_to",
            "assigned_tester",
            "reported_by"
        ),
        task_id=task_id
    )

    # --------------------------------------------------------
    # ONLY TESTERS
    # --------------------------------------------------------

    if request.user.role != "Tester":

        messages.error(
            request,
            "Only Testers can perform QA review."
        )

        return redirect(
            "task_detail",
            pk=task_id
        )

    # --------------------------------------------------------
    # VERIFY ASSIGNED TESTER
    # --------------------------------------------------------

    if task.assigned_tester != request.user:

        messages.error(
            request,
            "You are not assigned as the tester for this task."
        )

        return redirect(
            "task_detail",
            pk=task_id
        )

    # --------------------------------------------------------
    # ONLY IN REVIEW TASKS
    # --------------------------------------------------------

    if task.status != "In Review":

        messages.error(
            request,
            "Only tasks with In Review status can be reviewed."
        )

        return redirect(
            "task_detail",
            pk=task_id
        )

    # --------------------------------------------------------
    # GET QA STATUS
    # --------------------------------------------------------

    new_status = request.POST.get(
        "status",
        ""
    ).strip()

    allowed_statuses = [
        "Completed",
        "In Progress",
    ]

    if new_status not in allowed_statuses:

        messages.error(
            request,
            "Invalid QA status."
        )

        return redirect(
            "task_detail",
            pk=task_id
        )

    # --------------------------------------------------------
    # GET TESTER COMMENT
    # --------------------------------------------------------

    qa_comment = request.POST.get(
        "comment_text",
        ""
    ).strip()

    # --------------------------------------------------------
    # COMMENT IS REQUIRED WHEN RETURNING FOR FIXES
    # --------------------------------------------------------

    if new_status == "In Progress" and not qa_comment:

        messages.error(
            request,
            "Please enter the issue or feedback before returning the task for fixes."
        )

        return redirect(
            "task_detail",
            pk=task_id
        )

    old_status = task.status

    # --------------------------------------------------------
    # UPDATE TASK STATUS
    # --------------------------------------------------------

    task.status = new_status

    if new_status == "Completed":

        task.completed_at = timezone.now()

    else:

        task.completed_at = None

    task.save(
        update_fields=[
            "status",
            "completed_at",
            "updated_at"
        ]
    )

    # --------------------------------------------------------
    # TESTER NAME
    # --------------------------------------------------------

    tester_name = (
        request.user.full_name
        or request.user.email
    )

    # ========================================================
    # SAVE QA COMMENT
    # ========================================================

    if qa_comment:

        CommentFile.objects.create(

            user=request.user,

            task=task,

            comment_text=qa_comment
        )

    # ========================================================
    # ACTIVITY
    # ========================================================

    if new_status == "Completed":

        action = "QA Approved"

        details = (
            f'{tester_name} approved '
            f'"{task.title}".'
        )

        report_type = "QA Review"

    else:

        action = "QA Returned for Fixes"

        details = (
            f'{tester_name} returned '
            f'"{task.title}" for fixes. '
            f'The task was changed from '
            f'"{old_status}" to "In Progress". '
            f'QA Comment: {qa_comment}'
        )

        report_type = "QA Review"

    ActivityReport.objects.create(

        user=request.user,

        project=task.project,

        task=task,

        action=action,

        old_status=old_status,

        new_status=new_status,

        details=details,

        report_type=report_type
    )

    # ========================================================
    # DEVELOPER
    # ========================================================

    developer = task.assigned_to

    if developer:

        if new_status == "Completed":

            create_notification(

                recipient=developer,

                sender=request.user,

                message=(
                    f'{tester_name} approved '
                    f'"{task.title}". '
                    f'The task has been completed.'
                ),

                notification_type="QA Approved",

                project=task.project,

                task=task
            )

        else:

            create_notification(

                recipient=developer,

                sender=request.user,

                message=(
                    f'{tester_name} returned '
                    f'"{task.title}" for fixes. '
                    f'QA Comment: {qa_comment}'
                ),

                notification_type="QA Rejected",

                project=task.project,

                task=task
            )

    # ========================================================
    # SUCCESS / WARNING MESSAGE
    # ========================================================

    if new_status == "Completed":

        messages.success(
            request,
            (
                "QA passed successfully. "
                "The task has been marked Completed."
            )
        )

    else:

        messages.warning(
            request,
            (
                "QA found an issue. "
                "The comment was saved and the task "
                "was returned to the developer for fixes."
            )
        )

    return redirect(
        "task_detail",
        pk=task_id
    )
# ============================================================
# BUG / ISSUE MANAGEMENT
# ============================================================
# ============================================================
# BUG / ISSUE MANAGEMENT
# ============================================================

@login_required
def bug_issue_queue(request):

    # --------------------------------------------------------
    # TESTER
    # --------------------------------------------------------
    if request.user.role == "Tester":

        bugs = Task.objects.filter(
            task_type="Issue"
        )

    # --------------------------------------------------------
    # DEVELOPER
    #
    # Show:
    # 1. Normal Issue/Bug tasks assigned to this developer
    # 2. Tasks returned by QA for fixes
    # --------------------------------------------------------
    elif request.user.role == "Developer":

        bugs = Task.objects.filter(
            assigned_to=request.user
        ).filter(
            Q(task_type="Issue")
            |
            Q(
                status="In Progress",
                activityreport__action="QA Returned for Fixes"
            )
        ).distinct()

    # --------------------------------------------------------
    # CLIENT
    # --------------------------------------------------------
    elif request.user.role == "Client":

        bugs = Task.objects.filter(
            task_type="Issue",
            project__client=request.user
        )

    # --------------------------------------------------------
    # ADMIN / PROJECT MANAGER
    # --------------------------------------------------------
    else:

        bugs = Task.objects.filter(
            Q(task_type="Issue")
            |
            Q(
                status="In Progress",
                activityreport__action="QA Returned for Fixes"
            )
        ).distinct()

    # --------------------------------------------------------
    # OPTIMIZE QUERY
    # --------------------------------------------------------
    bugs = bugs.select_related(
        "project",
        "assigned_to",
        "reported_by"
    ).order_by(
        "-updated_at"
    )

    return render(
        request,
        "core/bug_issue_queue.html",
        {
            "bugs": bugs
        }
    )
# ============================================================
# REPORT BUG
# ============================================================
@login_required
def report_bug(request):

    # ============================================================
    # ONLY PROJECTS WHERE CURRENT TESTER IS A TEAM MEMBER
    # ============================================================
    projects = Project.objects.filter(
        team_members=request.user
    ).distinct().order_by('project_name')

    # ============================================================
    # POST - REPORT BUG
    # ============================================================
    if request.method == 'POST':

        project_id = request.POST.get('project')
        task_id = request.POST.get('task')
        title = request.POST.get('title')
        description = request.POST.get('description')
        severity = request.POST.get('severity')
        priority = request.POST.get('priority')

        # --------------------------------------------------------
        # GET PROJECT
        # --------------------------------------------------------
        project = get_object_or_404(
            Project,
            project_id=project_id,
            team_members=request.user
        )

        # --------------------------------------------------------
        # GET ORIGINAL TASK
        # --------------------------------------------------------
        original_task = None

        if task_id:
            original_task = get_object_or_404(
                Task,
                task_id=task_id,
                project=project
            )

        # --------------------------------------------------------
        # FIND DEVELOPER RESPONSIBLE FOR ORIGINAL TASK
        # --------------------------------------------------------
        developer = None

        if original_task:
            developer = original_task.assigned_to

        # --------------------------------------------------------
        # CREATE NEW BUG / ISSUE
        # --------------------------------------------------------
        bug = Task.objects.create(

            title=title,

            description=description,

            project=project,

            # Developer responsible for fixing the bug
            assigned_to=developer,

            # Tester who reported the bug
            reported_by=request.user,

            # Tester who found the issue
            assigned_tester=request.user,

            priority=priority or "Medium",

            severity=severity or "Medium",

            status="To Do",

            # IMPORTANT
            task_type="Issue",

            qa_status="Fixes Required",

            due_date=timezone.now().date(),

            # Link bug to original task
            related_task=original_task
        )

        # ========================================================
        # SEND NOTIFICATION TO DEVELOPER
        # ========================================================
        if developer:


            Notification.objects.create(
            recipient=developer,
            sender=request.user,
        project=project,
        task=bug,
        message=(
            f"{request.user.full_name or request.user.email} "
            f"reported a bug: {bug.title}"
        ),
        notification_type="Bug Report"
    )

        # ========================================================
        # REDIRECT TO THE NEW BUG
        # ========================================================
        return redirect(
            'task_detail',
            bug.task_id
        )

    # ============================================================
    # GET - SHOW REPORT BUG PAGE
    # ============================================================
    return render(
        request,
        'core/report_bug.html',
        {
            'projects': projects,
        }
    )
# ============================================================
# UNRESOLVED ISSUES
# ============================================================

@login_required
def unresolved_issues_view(request):

    issues = Task.objects.filter(
        task_type="Issue"
    ).exclude(
        status="Completed"
    ).select_related(
        "project",
        "reported_by",
        "assigned_to"
    ).order_by(
        "-updated_at"
    )

    if request.user.role == "Developer":

        issues = issues.filter(
            assigned_to=request.user
        )

    elif request.user.role == "Client":

        issues = issues.filter(
            project__client=request.user
        )

    return render(
        request,
        "core/unresolved_issues.html",
        {
            "issues": issues
        }
    )


# ============================================================
# USER MANAGEMENT
# ============================================================

@login_required
def users_view(request):

    if not is_admin(request.user):

        messages.error(
            request,
            "Only administrators can manage users."
        )

        return redirect("dashboard")

    search_query = request.GET.get(
        "search",
        ""
    ).strip()

    users_list = CustomUser.objects.all().order_by(
        "email"
    )

    if search_query:

        users_list = users_list.filter(

            Q(full_name__icontains=search_query)

            | Q(email__icontains=search_query)

            | Q(phone__icontains=search_query)

            | Q(role__icontains=search_query)
        )

    total_users = CustomUser.objects.count()

    active_users = CustomUser.objects.filter(
        status="Active"
    ).count()

    context = {

        "users_list": users_list,

        "search_query": search_query,

        "total_users": total_users,

        "active_users": active_users,
    }

    return render(
        request,
        "core/users.html",
        context
    )


# ============================================================
# EDIT USER
# ============================================================

@login_required
def user_edit_view(request, pk):

    if not is_admin(request.user):

        messages.error(
            request,
            "Only administrators can edit users."
        )

        return redirect("users")

    user = get_object_or_404(
        CustomUser,
        pk=pk
    )

    if request.method == "POST":

        full_name = request.POST.get(
            "full_name",
            ""
        ).strip()

        email = request.POST.get(
            "email",
            ""
        ).strip()

        phone = request.POST.get(
            "phone",
            ""
        ).strip()

        role = request.POST.get(
            "role",
            user.role
        )

        status = request.POST.get(
            "status",
            user.status
        )

        if not email:

            messages.error(
                request,
                "Email is required."
            )

            return redirect(
                "user_edit",
                pk=user.pk
            )

        existing_user = CustomUser.objects.filter(
            email=email
        ).exclude(
            pk=user.pk
        ).first()

        if existing_user:

            messages.error(
                request,
                "Another account already uses this email."
            )

            return redirect(
                "user_edit",
                pk=user.pk
            )

        user.full_name = full_name

        user.email = email

        user.phone = phone

        user.role = role

        user.status = status

        user.save()

        messages.success(
            request,
            "User updated successfully."
        )

        return redirect("users")

    return render(
        request,
        "core/user_edit.html",
        {
            "user_obj": user
        }
    )


# ============================================================
# DELETE USER
# ============================================================

@login_required
def user_delete_view(request, pk):

    if not is_admin(request.user):

        messages.error(
            request,
            "Only administrators can delete users."
        )

        return redirect("users")

    user = get_object_or_404(
        CustomUser,
        pk=pk
    )

    if user.pk == request.user.pk:

        messages.error(
            request,
            "You cannot delete your own account."
        )

        return redirect("users")

    if request.method != "POST":

        messages.error(
            request,
            "Invalid delete request."
        )

        return redirect("users")

    email = user.email

    user.delete()

    messages.success(
        request,
        f"User {email} was deleted successfully."
    )

    return redirect("users")


# ============================================================
# ACTIVITY
# ============================================================
@login_required
def activity_view(request):

    search_query = request.GET.get(
        "q",
        ""
    ).strip()

    selected_user = request.GET.get(
        "user",
        ""
    ).strip()

    selected_type = request.GET.get(
        "type",
        ""
    ).strip()

    # --------------------------------------------------------
    # BASE ACTIVITIES
    # --------------------------------------------------------

    logs = ActivityReport.objects.select_related(
        "user",
        "project",
        "task"
    ).order_by(
        "-generated_at"
    )

    # --------------------------------------------------------
    # DEVELOPER / TESTER
    # ONLY SHOW THEIR OWN ACTIVITIES
    # --------------------------------------------------------

    if request.user.role in [
        "Developer",
        "Tester"
    ]:

        logs = logs.filter(
            user=request.user
        )

    # --------------------------------------------------------
    # ADMIN / PROJECT MANAGER
    # CAN SEE ALL ACTIVITIES
    # --------------------------------------------------------

    elif (
        request.user.is_superuser
        or request.user.role in [
            "Admin",
            "Project Manager"
        ]
    ):

        # Keep all activities
        pass

    # --------------------------------------------------------
    # CLIENT
    # ONLY SHOW ACTIVITIES FROM THEIR PROJECTS
    # --------------------------------------------------------

    elif request.user.role == "Client":

        logs = logs.filter(
            project__client=request.user
        )

    # --------------------------------------------------------
    # SEARCH
    # --------------------------------------------------------

    if search_query:

        logs = logs.filter(

            Q(action__icontains=search_query)

            | Q(
                user__email__icontains=search_query
            )

            | Q(
                project__project_name__icontains=search_query
            )

            | Q(
                task__title__icontains=search_query
            )
        )

    # --------------------------------------------------------
    # USER FILTER
    #
    # Only Admin / PM should be able to filter by users.
    # Developer / Tester must stay restricted to themselves.
    # --------------------------------------------------------

    if selected_user and request.user.role in [
        "Admin",
        "Project Manager"
    ]:

        logs = logs.filter(
            user_id=selected_user
        )

    # --------------------------------------------------------
    # ACTIVITY TYPE FILTER
    # --------------------------------------------------------

    if selected_type == "project":

        logs = logs.filter(
            project__isnull=False
        )

    elif selected_type == "task":

        logs = logs.filter(
            task__isnull=False
        )

    elif selected_type == "user":

        logs = logs.filter(
            user__isnull=False
        )

    # --------------------------------------------------------
    # STATISTICS
    # --------------------------------------------------------

    total_activities = logs.count()

    today = timezone.localdate()

    today_activities = logs.filter(
        generated_at__date=today
    ).count()

    completed_activities = logs.filter(
        action__icontains="completed"
    ).count()

    # Active users
    active_users = CustomUser.objects.filter(
        is_active=True
    ).count()

    # User dropdown
    activity_users = CustomUser.objects.filter(
        is_active=True
    ).order_by(
        "email"
    )

    context = {

        "logs": logs,

        "total_activities": total_activities,

        "today_activities": today_activities,

        "completed_activities": completed_activities,

        "active_users": active_users,

        "activity_users": activity_users,

        "search_query": search_query,

        "selected_user": selected_user,

        "selected_type": selected_type,
    }

    return render(
        request,
        "core/activity.html",
        context
    )
# ============================================================
# NOTIFICATIONS
# ============================================================
@login_required
def notifications_view(request):

    notifications = (
        Notification.objects
        .filter(
            recipient=request.user
        )
        .select_related(
            "sender",
            "project",
            "task"
        )
        .order_by(
            "-created_at"
        )
    )

    unread_count = notifications.filter(
        is_read=False
    ).count()

    return render(
        request,
        "core/notifications.html",
        {
            "notifications": notifications,
            "unread_count": unread_count,
        }
    )


# ============================================================
# MARK NOTIFICATION READ
# ============================================================

@login_required
def mark_notification_read(
    request,
    notification_id
):

    notification = get_object_or_404(

        Notification,

        id=notification_id,

        recipient=request.user
    )

    notification.is_read = True

    notification.save(
        update_fields=[
            "is_read"
        ]
    )

    if notification.task:

        return redirect(
            "task_detail",
            pk=notification.task.pk
        )

    return redirect(
        "notifications"
    )


# ============================================================
# MARK ALL NOTIFICATIONS READ
# ============================================================

@login_required
def mark_all_notifications_read(request):

    if request.method == "POST":

        Notification.objects.filter(
            recipient=request.user,
            is_read=False
        ).update(
            is_read=True
        )

        messages.success(
            request,
            "All notifications marked as read."
        )

    return redirect(
        "notifications"
    )


# ============================================================
# REPORTS
# ============================================================

@login_required
def reports_view(request):

    if not is_admin(request.user) and not is_project_manager(request.user):

        messages.error(
            request,
            "You do not have permission to access reports."
        )

        return redirect("dashboard")

    today = timezone.localdate()

    projects = Project.objects.all()

    total_projects = projects.count()

    active_projects = projects.filter(
        status="Active"
    ).count()

    completed_projects = projects.filter(
        status="Completed"
    ).count()

    planning_projects = projects.filter(
        status="Planning"
    ).count()

    overdue_projects = projects.filter(
        deadline__lt=today
    ).exclude(
        status__in=[
            "Completed",
            "Cancelled"
        ]
    ).count()

    total_tasks = Task.objects.count()

    todo_tasks = Task.objects.filter(
        status="To Do"
    ).count()

    in_progress_tasks = Task.objects.filter(
        status="In Progress"
    ).count()

    review_tasks = Task.objects.filter(
        status="In Review"
    ).count()

    completed_tasks = Task.objects.filter(
        status="Completed"
    ).count()

    overdue_tasks = Task.objects.filter(
        due_date__lt=today
    ).exclude(
        status="Completed"
    ).count()

    completion_rate = (

        round(
            (completed_tasks / total_tasks) * 100
        )

        if total_tasks

        else 0
    )

    total_issues = Task.objects.filter(
        task_type="Issue"
    ).count()

    unresolved_issues = Task.objects.filter(
        task_type="Issue"
    ).exclude(
        status="Completed"
    ).count()

    resolved_issues = Task.objects.filter(
        task_type="Issue",
        status="Completed"
    ).count()

    critical_issues = Task.objects.filter(
        task_type="Issue",
        severity="Critical"
    ).exclude(
        status="Completed"
    ).count()

    high_issues = Task.objects.filter(
        task_type="Issue",
        severity="High"
    ).exclude(
        status="Completed"
    ).count()

    team_users = CustomUser.objects.filter(
        role__in=[
            "Developer",
            "Tester"
        ],
        is_active=True
    )

    team_performance = []

    for user in team_users:

        assigned = Task.objects.filter(
            assigned_to=user
        ).count()

        completed = Task.objects.filter(
            assigned_to=user,
            status="Completed"
        ).count()

        pending = Task.objects.filter(
            assigned_to=user
        ).exclude(
            status="Completed"
        ).count()

        in_review = Task.objects.filter(
            assigned_to=user,
            status="In Review"
        ).count()

        completion_percentage = (

            round(
                (completed / assigned) * 100
            )

            if assigned

            else 0
        )

        team_performance.append({

            "user": user,

            "assigned": assigned,

            "completed": completed,

            "pending": pending,

            "in_review": in_review,

            "completion_percentage": completion_percentage,
        })

    overdue_task_list = Task.objects.filter(
        due_date__lt=today
    ).exclude(
        status="Completed"
    ).select_related(
        "project",
        "assigned_to"
    ).order_by(
        "due_date"
    )[:10]

    upcoming_tasks = Task.objects.filter(
        due_date__gte=today
    ).exclude(
        status="Completed"
    ).select_related(
        "project",
        "assigned_to"
    ).order_by(
        "due_date"
    )[:10]

    recent_activity = ActivityReport.objects.select_related(
        "user",
        "project",
        "task"
    ).order_by(
        "-generated_at"
    )[:10]

    context = {

        "total_projects": total_projects,

        "active_projects": active_projects,

        "completed_projects": completed_projects,

        "planning_projects": planning_projects,

        "overdue_projects": overdue_projects,

        "total_tasks": total_tasks,

        "todo_tasks": todo_tasks,

        "in_progress_tasks": in_progress_tasks,

        "review_tasks": review_tasks,

        "completed_tasks": completed_tasks,

        "overdue_tasks": overdue_tasks,

        "completion_rate": completion_rate,

        "total_issues": total_issues,

        "unresolved_issues": unresolved_issues,

        "resolved_issues": resolved_issues,

        "critical_issues": critical_issues,

        "high_issues": high_issues,

        "team_performance": team_performance,

        "overdue_task_list": overdue_task_list,

        "upcoming_tasks": upcoming_tasks,

        "recent_activity": recent_activity,
    }

    return render(
        request,
        "core/reports.html",
        context
    )


# ============================================================
# TASK REPORT
# ============================================================

@login_required
def task_report_view(request):

    tasks = Task.objects.select_related(
        "project",
        "assigned_to",
        "reported_by"
    ).order_by(
        "-created_at"
    )

    if request.user.role == "Client":

        tasks = tasks.filter(
            project__client=request.user
        )

    elif request.user.role in [
        "Developer",
        "Tester"
    ]:

        tasks = tasks.filter(
            assigned_to=request.user
        )

    total_tasks = tasks.count()

    todo_tasks = tasks.filter(
        status="To Do"
    ).count()

    open_tasks = tasks.filter(
        status="Open"
    ).count()

    in_progress_tasks = tasks.filter(
        status="In Progress"
    ).count()

    review_tasks = tasks.filter(
        status="In Review"
    ).count()

    completed_tasks = tasks.filter(
        status="Completed"
    ).count()

    pending_tasks = tasks.filter(
        status="Pending"
    ).count()

    overdue_tasks = tasks.filter(
        due_date__lt=timezone.localdate()
    ).exclude(
        status="Completed"
    ).count()

    high_priority_tasks = tasks.filter(
        priority="High"
    ).exclude(
        status="Completed"
    ).count()

    completion_rate = (

        round(
            (completed_tasks / total_tasks) * 100
        )

        if total_tasks

        else 0
    )

    context = {

        "tasks": tasks,

        "total_tasks": total_tasks,

        "todo_tasks": todo_tasks,

        "open_tasks": open_tasks,

        "in_progress_tasks": in_progress_tasks,

        "review_tasks": review_tasks,

        "pending_tasks": pending_tasks,

        "completed_tasks": completed_tasks,

        "overdue_tasks": overdue_tasks,

        "high_priority_tasks": high_priority_tasks,

        "completion_rate": completion_rate,
    }

    return render(
        request,
        "core/task_report.html",
        context
    )


# ============================================================
# PROJECT REPORT
# ============================================================

@login_required
def project_report_view(request):

    projects = Project.objects.all().select_related(
        "client",
        "created_by"
    )

    if request.user.role == "Client":

        projects = projects.filter(
            client=request.user
        )

    project_data = []

    for project in projects:

        project_tasks = Task.objects.filter(
            project=project
        )

        total_tasks = project_tasks.count()

        completed_tasks = project_tasks.filter(
            status="Completed"
        ).count()

        progress = (

            round(
                (completed_tasks / total_tasks) * 100
            )

            if total_tasks

            else 0
        )

        project_data.append({

            "project": project,

            "total_tasks": total_tasks,

            "completed_tasks": completed_tasks,

            "progress": progress,
        })

    context = {

        "project_data": project_data,

        "total_projects": projects.count(),
    }

    return render(
        request,
        "core/project_report.html",
        context
    )


# ============================================================
# TEAM REPORT
# ============================================================

@login_required
def team_report_view(request):

    if not is_admin(request.user) and not is_project_manager(request.user):

        messages.error(
            request,
            "You do not have permission to access the team report."
        )

        return redirect("dashboard")

    users = CustomUser.objects.filter(
        is_active=True
    ).order_by(
        "role",
        "email"
    )

    team_data = []

    for user in users:

        assigned_tasks = Task.objects.filter(
            assigned_to=user
        )

        total_tasks = assigned_tasks.count()

        completed_tasks = assigned_tasks.filter(
            status="Completed"
        ).count()

        in_progress_tasks = assigned_tasks.filter(
            status="In Progress"
        ).count()

        completion_percentage = (

            round(
                (completed_tasks / total_tasks) * 100
            )

            if total_tasks

            else 0
        )

        team_data.append({

            "user": user,

            "total_tasks": total_tasks,

            "completed_tasks": completed_tasks,

            "in_progress_tasks": in_progress_tasks,

            "completion_percentage": completion_percentage,
        })

    context = {

        "team_data": team_data,
    }

    return render(
        request,
        "core/team_report.html",
        context
    )


# ============================================================
# DEADLINE REPORT
# ============================================================

@login_required
def deadline_report_view(request):

    today = timezone.localdate()

    overdue_tasks = Task.objects.filter(
        due_date__lt=today
    ).exclude(
        status="Completed"
    ).select_related(
        "project",
        "assigned_to"
    ).order_by(
        "due_date"
    )

    due_today = Task.objects.filter(
        due_date=today
    ).exclude(
        status="Completed"
    ).select_related(
        "project",
        "assigned_to"
    ).order_by(
        "due_date"
    )

    upcoming_tasks = Task.objects.filter(
        due_date__gt=today,
        due_date__lte=today + timedelta(days=7)
    ).exclude(
        status="Completed"
    ).select_related(
        "project",
        "assigned_to"
    ).order_by(
        "due_date"
    )

    if request.user.role == "Client":

        overdue_tasks = overdue_tasks.filter(
            project__client=request.user
        )

        due_today = due_today.filter(
            project__client=request.user
        )

        upcoming_tasks = upcoming_tasks.filter(
            project__client=request.user
        )

    elif request.user.role in [
        "Developer",
        "Tester"
    ]:

        overdue_tasks = overdue_tasks.filter(
            assigned_to=request.user
        )

        due_today = due_today.filter(
            assigned_to=request.user
        )

        upcoming_tasks = upcoming_tasks.filter(
            assigned_to=request.user
        )

    context = {

        "today": today,

        "overdue_tasks": overdue_tasks,

        "due_today": due_today,

        "upcoming_tasks": upcoming_tasks,

        "overdue_count": overdue_tasks.count(),

        "today_count": due_today.count(),

        "upcoming_count": upcoming_tasks.count(),
    }

    return render(
        request,
        "core/deadline_report.html",
        context
    )


# ============================================================
# ACTIVITY REPORT
# ============================================================

@login_required
def activity_report_view(request):

    logs = ActivityReport.objects.select_related(
        "user",
        "project",
        "task"
    ).order_by(
        "-generated_at"
    )

    total_activities = logs.count()

    today = timezone.localdate()

    today_activities = logs.filter(
        generated_at__date=today
    ).count()

    project_activities = logs.filter(
        project__isnull=False
    ).count()

    task_activities = logs.filter(
        task__isnull=False
    ).count()

    completed_activities = logs.filter(
        action__icontains="completed"
    ).count()

    context = {

        "logs": logs,

        "total_activities": total_activities,

        "today_activities": today_activities,

        "project_activities": project_activities,

        "task_activities": task_activities,

        "completed_activities": completed_activities,
    }

    return render(
        request,
        "core/activity_report.html",
        context
    )


# ============================================================
# EXPORT PROJECTS TO PDF
# ============================================================

@login_required
def export_projects_pdf(request):

    response = HttpResponse(
        content_type="application/pdf"
    )

    response["Content-Disposition"] = (
        'attachment; filename="project_summary.pdf"'
    )

    pdf = canvas.Canvas(response)

    pdf.setTitle(
        "Project Summary Report"
    )

    # --------------------------------------------------------
    # HEADER
    # --------------------------------------------------------

    pdf.setFont(
        "Helvetica-Bold",
        18
    )

    pdf.drawString(
        50,
        800,
        "PROJECT HUB - PROJECT SUMMARY"
    )

    pdf.setFont(
        "Helvetica",
        10
    )

    pdf.drawString(
        50,
        780,
        "Project Management System"
    )

    pdf.drawString(
        50,
        765,
        f"Generated: {timezone.localdate()}"
    )

    # --------------------------------------------------------
    # PROJECTS
    # --------------------------------------------------------

    y = 735

    projects = Project.objects.all().order_by(
        "project_name"
    )

    if request.user.role == "Client":

        projects = projects.filter(
            client=request.user
        )

    for project in projects:

        project_name = getattr(
            project,
            "project_name",
            "Unnamed Project"
        )

        status = getattr(
            project,
            "status",
            "N/A"
        )

        client_name = ""

        if getattr(project, "client", None):

            client_name = (
                project.client.full_name
                or project.client.email
            )

        pdf.setFont(
            "Helvetica-Bold",
            11
        )

        pdf.drawString(
            50,
            y,
            str(project_name)[:90]
        )

        y -= 18

        pdf.setFont(
            "Helvetica",
            9
        )

        pdf.drawString(
            70,
            y,
            f"Status: {status}"
        )

        y -= 14

        if client_name:

            pdf.drawString(
                70,
                y,
                f"Client: {client_name[:70]}"
            )

            y -= 14

        if getattr(project, "deadline", None):

            pdf.drawString(
                70,
                y,
                f"Deadline: {project.deadline}"
            )

            y -= 14

        y -= 15

        if y < 60:

            pdf.showPage()

            y = 800

    if not projects.exists():

        pdf.setFont(
            "Helvetica",
            10
        )

        pdf.drawString(
            50,
            y,
            "No projects found."
        )

    pdf.save()

    return response


# ============================================================
# EXPORT TASKS TO CSV
# ============================================================

@login_required
def export_tasks_csv(request):

    response = HttpResponse(
        content_type="text/csv"
    )

    response["Content-Disposition"] = (
        'attachment; filename="tasks_report.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        "Task",
        "Project",
        "Type",
        "Status",
        "Priority",
        "Assigned To",
        "Reported By",
        "Due Date"
    ])

    tasks = Task.objects.select_related(
        "project",
        "assigned_to",
        "reported_by"
    ).all()

    if request.user.role == "Client":

        tasks = tasks.filter(
            project__client=request.user
        )

    elif request.user.role in [
        "Developer",
        "Tester"
    ]:

        tasks = tasks.filter(
            assigned_to=request.user
        )

    for task in tasks:

        project_name = ""

        if task.project:

            project_name = (
                task.project.project_name
            )

        assigned_to = ""

        if task.assigned_to:

            assigned_to = (
                task.assigned_to.full_name
                or task.assigned_to.email
            )

        reported_by = ""

        if task.reported_by:

            reported_by = (
                task.reported_by.full_name
                or task.reported_by.email
            )

        writer.writerow([

            task.title,

            project_name,

            task.task_type,

            task.status,

            task.priority,

            assigned_to,

            reported_by,

            task.due_date or "",
        ])

    return response