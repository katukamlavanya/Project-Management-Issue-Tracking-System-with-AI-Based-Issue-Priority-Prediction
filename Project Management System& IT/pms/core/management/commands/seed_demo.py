from django.core.management.base import BaseCommand
from django.tasks import tasks
from core.models import users, projects, tasks
from django.utils import timezone

class Command(BaseCommand):
    help = 'Seeds initial demo database items'

    def handle(self, *args, **kwargs):
        if not users.objects.filter(username='admin').exists():
            admin_user = users.objects.create_superuser('admin', 'admin@example.com', 'admin123', role='Admin')
            dev_user = users.objects.create_user('developer1', 'dev@example.com', 'dev123', role='Developer')

            project = projects.objects.create(
                project_name="SyncFrame Core Engine",
                description="Core framework build for workflow automation.",
                start_date=timezone.now().date(),
                end_date=timezone.now().date(),
                deadline=timezone.now().date(),
                created_by=admin_user,
                status="In Progress"
            )
            project.members.add(dev_user)

            tasks.objects.create(
                project=project,
                title="API Authentication Endpoint",
                description="Build OAuth login endpoints.",
                assigned_to=dev_user,
                reported_by=admin_user,
                due_date=timezone.now().date()
            )
            self.stdout.write(self.style.SUCCESS("Database seeded successfully!"))