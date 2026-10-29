from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.conf import settings

class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('The Email field must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ('Project Manager', 'Project Manager'),
        ('Developer', 'Developer/Team Member'),
        ('Tester', 'Tester / Quality Analyst'),
        ('Client', 'Client/Customer'),
    )
    STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    )
    full_name = models.CharField(max_length=150, unique=True, null=True, blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='Developer')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')

    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    
    class Meta:
        db_table = 'users'

    def __str__(self):
        return f"{self.email} ({self.role})"
    
class Project(models.Model):
    project_id = models.AutoField(primary_key=True)

    project_name = models.CharField(max_length=200)
    description = models.TextField()

    start_date = models.DateField()
    end_date = models.DateField()
    deadline = models.DateField()
    
    client = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name='client_projects',
    limit_choices_to={'role': 'Client'},
    db_column='client_id'
)

    STATUS_CHOICES = [
        ('Planning', 'Planning'),
        ('In Progress', 'In Progress'),
        ('On Hold', 'On Hold'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    PRIORITY_CHOICES = [
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Critical', 'Critical'),
    ]

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Planning'
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='Medium'
    )
    created_by = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE,
    related_name='created_projects',
    db_column='created_by'
)
    
    client = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name='client_projects',
    limit_choices_to={'role': 'Client'},
    db_column='client_id'
)
    
    team_members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name='assigned_projects',
        db_column='team_members'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'projects'

    def __str__(self):
        return self.project_name

class Task(models.Model):

    TASK_TYPE_CHOICES = (
        ('Task', 'Task'),
        ('Issue', 'Issue/Bug'),
    )

    SEVERITY_CHOICES = (
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Critical', 'Critical'),
    )

    PRIORITY_CHOICES = (
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Critical', 'Critical'),
    )

    STATUS_CHOICES = (
        ('To Do', 'To Do'),
        ('In Progress', 'In Progress'),
        ('In Review', 'In Review'),
        ('Completed', 'Completed'),
        ('Blocked', 'Blocked'),
    )

    task_id = models.AutoField(primary_key=True)

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='tasks',
        db_column='project_id'
    )

    title = models.CharField(max_length=150)

    description = models.TextField()

    # --------------------------------------------------------
    # DEVELOPER
    # --------------------------------------------------------

    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_tasks',
        db_column='assigned_to',
        limit_choices_to={'role': 'Developer'}
    )
    qa_status = models.CharField(
    max_length=30,
    choices=[
        ("Not Tested", "Not Tested"),
        ("In Review", "In Review"),
        ("Fixes Required", "Fixes Required"),
        ("Passed", "Passed"),
    ],
    default="Not Tested"
)
    
    related_task = models.ForeignKey(
    "self",
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name="reported_issues",
    db_column="related_task_id"
)

    # --------------------------------------------------------
    # TESTER / QA
    # --------------------------------------------------------

    assigned_tester = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='qa_tasks',
        db_column='assigned_tester',
        limit_choices_to={'role': 'Tester'}
    )

    reported_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reported_tasks',
        db_column='reported_by'
    )

    task_type = models.CharField(
        max_length=50,
        choices=TASK_TYPE_CHOICES,
        default='Task'
    )

    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
        blank=True,
        null=True
    )

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='Medium'
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='To Do'
    )

    due_date = models.DateField()

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        db_table = 'tasks'

    def __str__(self):
        return f"[{self.task_type}] {self.title}"


class CommentFile(models.Model):
    record_id = models.AutoField(primary_key=True)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        db_column='user_id'
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column='project_id'
    )

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        db_column='task_id'
    )

    comment_text = models.TextField(
        null=True,
        blank=True
    )

    attachment_type = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    file_name = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )

    file_path = models.FileField(
        upload_to='attachments/',
        null=True,
        blank=True
    )

    file_type = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = 'comments_files'

    file_path = models.FileField(
        upload_to='attachments/',
        null=True,
        blank=True
    )

    file_type = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = 'comments_files'

class ActivityReport(models.Model):
    log_id = models.AutoField(primary_key=True)
    
    # Updated to use settings.AUTH_USER_MODEL
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, db_column='user_id')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True, blank=True, db_column='project_id')
    task = models.ForeignKey(Task, on_delete=models.CASCADE, null=True, blank=True, db_column='task_id')
    
    issue_id = models.IntegerField(null=True, blank=True)
    action = models.CharField(max_length=100)
    old_status = models.CharField(max_length=30, null=True, blank=True)
    new_status = models.CharField(max_length=30, null=True, blank=True)
    details = models.TextField(null=True, blank=True)
    report_type = models.CharField(max_length=50, null=True, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'activity_reports'

class Notification(models.Model):

    recipient = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="received_notifications"
    )

    sender = models.ForeignKey(
        CustomUser,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="sent_notifications"
    )

    message = models.TextField()

    notification_type = models.CharField(
        max_length=100,
        default="General"
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        sender_name = (
            self.sender.full_name
            if self.sender
            else "System"
        )

        return f"{sender_name} → {self.recipient.email}: {self.message}"