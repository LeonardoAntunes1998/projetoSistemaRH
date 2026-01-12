"""Management command to seed initial data."""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission as DjangoPermission
from app.accounts.models import User, Permission, RolePermission
from app.org.models import Department, JobPosition, Unit, DocumentType, ProcessStage, RequestType
from app.integrations.models import N8NIntegration
import logging

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Seed initial data for the DSS-RH System'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🌱 Iniciando seed de dados iniciais...'))
        
        # Create Admin User
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser(
                username='admin',
                email='admin@dss.local',
                password='admin123',
                first_name='Administrador',
                last_name='Sistema',
                role='admin'
            )
            self.stdout.write(self.style.SUCCESS('✓ Admin user created (admin/admin123)'))
        else:
            self.stdout.write('Admin user already exists')
        
        # Create test users
        test_users = [
            {'username': 'manager', 'email': 'manager@dss.local', 'password': 'manager123', 'role': 'rh_manager', 'name': 'Gerente RH'},
            {'username': 'analyst', 'email': 'analyst@dss.local', 'password': 'analyst123', 'role': 'rh_analyst', 'name': 'Analista RH'},
            {'username': 'officer', 'email': 'officer@dss.local', 'password': 'officer123', 'role': 'contract_officer', 'name': 'Fiscal Contrato'},
            {'username': 'employee', 'email': 'employee@dss.local', 'password': 'employee123', 'role': 'employee', 'name': 'Colaborador'},
        ]
        
        for user_data in test_users:
            if not User.objects.filter(username=user_data['username']).exists():
                User.objects.create_user(
                    username=user_data['username'],
                    email=user_data['email'],
                    password=user_data['password'],
                    first_name=user_data['name'].split()[0],
                    last_name=' '.join(user_data['name'].split()[1:]),
                    role=user_data['role']
                )
                self.stdout.write(self.style.SUCCESS(f"✓ User {user_data['username']} created"))
        
        # Create Departments
        departments = [
            'Recursos Humanos',
            'TI / Desenvolvimento',
            'Administrativo',
            'Financeiro',
            'Vendas',
            'Marketing',
        ]
        
        for dept_name in departments:
            Department.objects.get_or_create(name=dept_name)
        self.stdout.write(self.style.SUCCESS(f'✓ {len(departments)} departments created'))
        
        # Create Units
        units = [
            {'name': 'São Paulo', 'city': 'São Paulo', 'state': 'SP'},
            {'name': 'Rio de Janeiro', 'city': 'Rio de Janeiro', 'state': 'RJ'},
            {'name': 'Belo Horizonte', 'city': 'Belo Horizonte', 'state': 'MG'},
        ]
        
        for unit_data in units:
            Unit.objects.get_or_create(
                name=unit_data['name'],
                defaults={'city': unit_data['city'], 'state': unit_data['state']}
            )
        self.stdout.write(self.style.SUCCESS(f'✓ {len(units)} units created'))
        
        # Create Document Types
        doc_types = [
            {'name': 'CPF', 'code': 'CPF', 'is_required': True},
            {'name': 'RG', 'code': 'RG', 'is_required': True},
            {'name': 'CTPS', 'code': 'CTPS', 'is_required': True},
            {'name': 'Diploma/Certificado', 'code': 'DIPLOMA', 'is_required': False},
            {'name': 'Comprovante de Residência', 'code': 'RESIDENCE', 'is_required': True},
        ]
        
        for doc_type in doc_types:
            DocumentType.objects.get_or_create(
                code=doc_type['code'],
                defaults={'name': doc_type['name'], 'is_required': doc_type['is_required']}
            )
        self.stdout.write(self.style.SUCCESS(f'✓ {len(doc_types)} document types created'))
        
        # Create Process Stages
        stages = [
            {'name': 'Pré-triagem', 'order': 1},
            {'name': 'Triagem', 'order': 2},
            {'name': 'Entrevista 1', 'order': 3},
            {'name': 'Entrevista 2', 'order': 4},
            {'name': 'Teste Prático', 'order': 5},
            {'name': 'Decisão', 'order': 6},
            {'name': 'Contratação', 'order': 7},
        ]
        
        for stage in stages:
            ProcessStage.objects.get_or_create(
                name=stage['name'],
                order=stage['order']
            )
        self.stdout.write(self.style.SUCCESS(f'✓ {len(stages)} process stages created'))
        
        # Create Request Types
        request_types = [
            {'name': 'Férias', 'code': 'vacation'},
            {'name': 'Afastamento', 'code': 'time_off'},
            {'name': 'Declaração', 'code': 'declaration'},
            {'name': 'Atualização Cadastral', 'code': 'update_data'},
            {'name': 'Atestado Médico', 'code': 'medical_certificate'},
        ]
        
        for req_type in request_types:
            RequestType.objects.get_or_create(
                code=req_type['code'],
                defaults={'name': req_type['name']}
            )
        self.stdout.write(self.style.SUCCESS(f'✓ {len(request_types)} request types created'))
        
        # Create N8N Integrations
        integrations = [
            {'event_type': 'job_created', 'description': 'Dispara quando uma vaga é criada'},
            {'event_type': 'job_status_changed', 'description': 'Dispara quando status da vaga muda'},
            {'event_type': 'application_status_changed', 'description': 'Dispara quando status de candidatura muda'},
            {'event_type': 'onboarding_started', 'description': 'Dispara quando onboarding inicia'},
            {'event_type': 'onboarding_pending', 'description': 'Dispara quando há pendência de onboarding'},
            {'event_type': 'request_created', 'description': 'Dispara quando solicitação é criada'},
        ]
        
        for integration in integrations:
            N8NIntegration.objects.get_or_create(
                event_type=integration['event_type'],
                defaults={
                    'webhook_url': 'http://n8n:5678/webhook',
                    'description': integration['description'],
                    'is_active': False
                }
            )
        self.stdout.write(self.style.SUCCESS(f'✓ {len(integrations)} n8n integrations created'))
        
        self.stdout.write(self.style.SUCCESS('✅ Seed completado com sucesso!'))
        self.stdout.write(self.style.WARNING('\nLogins para teste:'))
        self.stdout.write('  admin / admin123')
        self.stdout.write('  manager / manager123')
        self.stdout.write('  analyst / analyst123')
        self.stdout.write('  officer / officer123')
        self.stdout.write('  employee / employee123')
