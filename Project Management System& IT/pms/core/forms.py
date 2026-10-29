from django import forms
from .models import CustomUser, Project, Task, CommentFile


# =========================================================
# USER SIGNUP FORM
# =========================================================

class CustomSignUpForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                'placeholder': '••••••••'
            }
        ),
        required=True
    )

    class Meta:
        model = CustomUser

        fields = [
            'full_name',
            'email',
            'password',
            'phone',
            'role'
        ]

        widgets = {

            'full_name': forms.TextInput(
                attrs={
                    'placeholder': 'Enter full name'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'placeholder': 'name@company.com'
                }
            ),

            'phone': forms.TextInput(
                attrs={
                    'placeholder': '+1 (555) 000-0000'
                }
            ),

            'role': forms.Select(),
        }

    def save(self, commit=True):

        user = super().save(commit=False)

        user.set_password(
            self.cleaned_data['password']
        )

        if commit:
            user.save()

        return user

# =========================================================
# PROJECT FORM
# =========================================================

class ProjectForm(forms.ModelForm):

    # -----------------------------------------------------
    # CLIENT
    # -----------------------------------------------------
    client = forms.ModelChoiceField(
        queryset=CustomUser.objects.filter(
            role='Client',
            status='Active'
        ).order_by('full_name'),
        required=True,
        empty_label="Select Client",
        widget=forms.Select(
            attrs={
                'class': 'form-input'
            }
        )
    )

    # -----------------------------------------------------
    # TEAM MEMBERS - DEVELOPERS AND TESTERS
    # -----------------------------------------------------
    team_members = forms.ModelMultipleChoiceField(
        queryset=CustomUser.objects.filter(
            role__in=['Developer', 'Tester'],
            status='Active'
        ).order_by('full_name'),
        required=True,
        widget=forms.CheckboxSelectMultiple(
            attrs={
                'class': 'team-checkbox'
            }
        )
    )

    class Meta:

        model = Project

        fields = [
            'project_name',
            'description',
            'start_date',
            'end_date',
            'deadline',
            'status',
            'priority',

            # IMPORTANT
            'client',

            'team_members',
        ]

        widgets = {

            'project_name': forms.TextInput(
                attrs={
                    'class': 'form-input',
                    'placeholder': 'Enter project name'
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'class': 'form-input',
                    'placeholder':
                        'Briefly describe the purpose and scope of this project.',
                    'rows': 5
                }
            ),

            'start_date': forms.DateInput(
                attrs={
                    'class': 'form-input',
                    'type': 'date'
                }
            ),

            'end_date': forms.DateInput(
                attrs={
                    'class': 'form-input',
                    'type': 'date'
                }
            ),

            'deadline': forms.DateInput(
                attrs={
                    'class': 'form-input',
                    'type': 'date'
                }
            ),

            'status': forms.Select(
                attrs={
                    'class': 'form-input'
                }
            ),

            'priority': forms.Select(
                attrs={
                    'class': 'form-input'
                }
            ),
        }

    def clean(self):

        cleaned_data = super().clean()

        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        deadline = cleaned_data.get('deadline')

        # -------------------------------------------------
        # END DATE VALIDATION
        # -------------------------------------------------
        if start_date and end_date:

            if end_date < start_date:

                self.add_error(
                    'end_date',
                    'End date cannot be before the start date.'
                )

        # -------------------------------------------------
        # DEADLINE CANNOT BE BEFORE START DATE
        # -------------------------------------------------
        if start_date and deadline:

            if deadline < start_date:

                self.add_error(
                    'deadline',
                    'Delivery deadline cannot be before the start date.'
                )

        # -------------------------------------------------
        # DEADLINE CANNOT BE AFTER END DATE
        # -------------------------------------------------
        if end_date and deadline:

            if deadline > end_date:

                self.add_error(
                    'deadline',
                    'Delivery deadline cannot be after the project end date.'
                )

        return cleaned_data


# =========================================================
# TASK FORM
# =========================================================

class TaskForm(forms.ModelForm):

    class Meta:
        model = Task

        fields = [
            'project',
            'title',
            'description',
            'assigned_to',
            'task_type',
            'severity',
            'priority',
            'status',
            'due_date',
        ]

        widgets = {
            'project': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_project',
            }),

            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task or issue title',
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Describe the task, requirement, or issue...',
            }),

            'assigned_to': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_assigned_to',
            }),

            'task_type': forms.Select(attrs={
                'class': 'form-control',
            }),

            'severity': forms.Select(attrs={
                'class': 'form-control',
            }),

            'priority': forms.Select(attrs={
                'class': 'form-control',
            }),

            'status': forms.Select(attrs={
                'class': 'form-control',
            }),

            'due_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                }
            ),
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        # -------------------------------------------------
        # PROJECTS
        # -------------------------------------------------

        self.fields['project'].queryset = Project.objects.all().order_by(
            'project_name'
        )

        # -------------------------------------------------
        # ASSIGNED TO
        # Initially show no users.
        # Users will be loaded after project selection.
        # -------------------------------------------------

        self.fields['assigned_to'].queryset = CustomUser.objects.none()

        self.fields['assigned_to'].empty_label = (
            'Select project first'
        )

        # -------------------------------------------------
        # IF PROJECT IS ALREADY SELECTED
        # -------------------------------------------------

        project_id = None

        # Existing instance
        if self.instance and self.instance.pk:
            project_id = self.instance.project_id

        # Project selected from POST
        if self.is_bound:
            project_id = self.data.get('project')

        if project_id:

            try:

                project = Project.objects.get(
                    project_id=project_id
                )

                self.fields['assigned_to'].queryset = (
                    project.team_members
                    .filter(
                        role__in=['Developer', 'Tester'],
                        status='Active'
                    )
                    .order_by('full_name')
                )

                self.fields['assigned_to'].empty_label = (
                    'Select team member'
                )

            except Project.DoesNotExist:

                self.fields['assigned_to'].queryset = (
                    CustomUser.objects.none()
                )

        # -------------------------------------------------
        # PRIORITY
        # -------------------------------------------------

        self.fields['priority'].choices = [
            ('', 'Select Priority'),
            ('Low', 'Low'),
            ('Medium', 'Medium'),
            ('High', 'High'),
            ('Critical', 'Critical'),
        ]

    # =====================================================
    # VALIDATION
    # =====================================================

    def clean(self):

        cleaned_data = super().clean()

        project = cleaned_data.get('project')
        assigned_to = cleaned_data.get('assigned_to')

        # -------------------------------------------------
        # MAKE SURE ASSIGNED USER BELONGS TO PROJECT
        # -------------------------------------------------

        if project and assigned_to:

            if not project.team_members.filter(
                pk=assigned_to.pk
            ).exists():

                self.add_error(
                    'assigned_to',
                    'This user is not a member of the selected project.'
                )

        return cleaned_data
# =========================================================
# COMMENT / FILE FORM
# =========================================================

class CommentFileForm(forms.ModelForm):

    class Meta:
        model = CommentFile

        fields = [
            'attachment_type',
            'comment_text',
            'file_path',
        ]

        widgets = {

            'attachment_type': forms.Select(
                choices=[
                    ('', 'Select attachment type'),
                    ('Document', 'Document'),
                    ('Screenshot', 'Screenshot'),
                    ('Test Evidence', 'Test Evidence'),
                    ('Report', 'Report'),
                    ('Design', 'Design'),
                    ('Source Code', 'Source Code'),
                    ('Other', 'Other'),
                ],
                attrs={
                    'class': 'form-control',
                }
            ),

            'comment_text': forms.Textarea(
                attrs={
                    'placeholder':
                        'Write an update, description, or note...',
                    'rows': 5,
                    'class': 'form-control',
                }
            ),

            'file_path': forms.ClearableFileInput(
                attrs={
                    'accept':
                        '.jpg,.jpeg,.png,.gif,.pdf,.doc,.docx,'
                        '.xls,.xlsx,.txt,.zip',
                    'class': 'form-control',
                }
            ),
        }

    def clean(self):

        cleaned_data = super().clean()

        comment = cleaned_data.get('comment_text')
        uploaded_file = cleaned_data.get('file_path')

        if not comment and not uploaded_file:
            raise forms.ValidationError(
                'Please enter a comment or upload a file.'
            )

        return cleaned_data