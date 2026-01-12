"""Models for recruitment module."""
from django.db import models
from django.core.validators import FileExtensionValidator
import uuid


class Job(models.Model):
    """Job openings."""
    
    STATUS_CHOICES = (
        ('draft', 'Rascunho'),
        ('open', 'Aberta'),
        ('closed', 'Fechada'),
        ('suspended', 'Suspensa'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=150)
    position = models.ForeignKey('org.JobPosition', on_delete=models.PROTECT, related_name='job_openings')
    department = models.ForeignKey('org.Department', on_delete=models.PROTECT, related_name='job_openings')
    unit = models.ForeignKey('org.Unit', on_delete=models.PROTECT, related_name='job_openings')
    description = models.TextField()
    requirements = models.TextField()
    vacancy_count = models.PositiveIntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    created_by = models.ForeignKey('accounts.User', on_delete=models.PROTECT, related_name='created_jobs')
    approved_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_jobs')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Vaga'
        verbose_name_plural = 'Vagas'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} ({self.position})"


class Candidate(models.Model):
    """Candidates (external persons applying for positions)."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField('accounts.User', on_delete=models.CASCADE, null=True, blank=True, related_name='candidate_profile')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    document_number = models.CharField(max_length=20, blank=True, null=True)
    curriculum = models.FileField(upload_to='curricula/', validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx'])])
    profile_text = models.TextField(blank=True, null=True)
    years_experience = models.PositiveIntegerField(default=0)
    last_company = models.CharField(max_length=200, blank=True, null=True)
    tags = models.CharField(max_length=500, blank=True, null=True, help_text="Comma-separated tags")
    priority = models.PositiveIntegerField(default=0, help_text="Higher number = higher priority")
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Candidato'
        verbose_name_plural = 'Candidatos'
        ordering = ['-priority', '-created_at']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Application(models.Model):
    """Job applications (candidates applying to jobs)."""
    
    STATUS_CHOICES = (
        ('submitted', 'Enviada'),
        ('screening', 'Em Triagem'),
        ('interview_scheduled', 'Entrevista Agendada'),
        ('interviewed', 'Entrevistada'),
        ('approved', 'Aprovada'),
        ('rejected', 'Rejeitada'),
        ('on_hold', 'Em Espera'),
        ('hired', 'Contratada'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name='applications')
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    current_stage = models.ForeignKey('org.ProcessStage', on_delete=models.SET_NULL, null=True, blank=True)
    notes = models.TextField(blank=True, null=True)
    rating = models.PositiveIntegerField(default=0, help_text="Rating from 0 to 5")
    assigned_to = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_applications')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Candidatura'
        verbose_name_plural = 'Candidaturas'
        ordering = ['-created_at']
        unique_together = ('candidate', 'job')
    
    def __str__(self):
        return f"{self.candidate} → {self.job.title}"


class Interview(models.Model):
    """Scheduled interviews."""
    
    INTERVIEW_TYPE_CHOICES = (
        ('phone', 'Telefone'),
        ('video', 'Vídeo'),
        ('in_person', 'Presencial'),
        ('practical', 'Teste Prático'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='interviews')
    interview_type = models.CharField(max_length=20, choices=INTERVIEW_TYPE_CHOICES)
    scheduled_at = models.DateTimeField()
    conducted_at = models.DateTimeField(null=True, blank=True)
    interviewer = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='conducted_interviews')
    location = models.CharField(max_length=200, blank=True, null=True)
    feedback = models.TextField(blank=True, null=True)
    score = models.PositiveIntegerField(default=0, help_text="Score from 0 to 10")
    result = models.CharField(max_length=20, choices=[('approved', 'Aprovado'), ('rejected', 'Rejeitado'), ('pending', 'Pendente')], default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Entrevista'
        verbose_name_plural = 'Entrevistas'
        ordering = ['-scheduled_at']
    
    def __str__(self):
        return f"Entrevista: {self.application.candidate} - {self.get_interview_type_display()}"


class CandidateTest(models.Model):
    """Knowledge tests/assessments for candidates."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='tests')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    link = models.URLField(help_text="Link to test/assessment")
    test_type = models.CharField(max_length=50, default='questionnaire')
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=20, choices=[('pending', 'Pendente'), ('completed', 'Concluído')], default='pending')
    
    class Meta:
        verbose_name = 'Teste de Candidato'
        verbose_name_plural = 'Testes de Candidato'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.application.candidate}"
