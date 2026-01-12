# 🔐 RBAC (Controle de Acesso Baseado em Papel)

Este documento descreve como o controle de acesso é implementado no sistema.

---

## 📌 Visão Geral

O sistema usa **Role-Based Access Control (RBAC)** através de:

1. **Campo `role` em User** → Define o papel do usuário
2. **Verificações em Views** → Cada view valida o role
3. **Middleware** → Log de ações para auditoria
4. **Templates** → Condicional de botões/menus por role

---

## 👥 Perfis (Roles)

### 1. **admin** - Administrador do Sistema

**Acesso:**
- CRUD completo de todos os módulos
- Gestão de usuários e perfis
- Configuração de parâmetros (departamentos, cargos, etc)
- Visualização de auditoria
- Configuração de integrações n8n

**Restrições:**
- Nenhuma (superuser)

**Exemplo de Código:**
```python
if request.user.role != 'admin':
    return HttpResponseForbidden("Acesso negado")
```

---

### 2. **rh_manager** - RH (Gestor)

**Acesso:**
- ✅ Criar/editar/aprovar vagas
- ✅ Aprovar/reprovar candidaturas
- ✅ Visualizar relatórios
- ✅ Gerenciar políticas (templates)
- ✅ Aprovar solicitações críticas
- ✅ Gerir banco de talentos

**Restrições:**
- ❌ Não pode editar parâmetros do sistema
- ❌ Não pode ver auditoria completa
- ❌ Não pode configurar integrações

**Verificação:**
```python
def job_create(request):
    if request.user.role not in ['admin', 'rh_manager']:
        return HttpResponseForbidden("Acesso negado")
```

---

### 3. **rh_analyst** - RH (Analista)

**Acesso:**
- ✅ Registrar candidaturas
- ✅ Triagem e atualização de status
- ✅ Agendar entrevistas
- ✅ Onboarding: checklists e coleta de documentos
- ✅ Acompanhar solicitações
- ✅ Disparar automações (webhooks)

**Restrições:**
- ❌ Não pode criar/editar vagas
- ❌ Não pode aprovar solicitações (só visualizar)
- ❌ Não pode editar dados de usuários

**Verificação:**
```python
def application_status_change(request, pk):
    if request.user.role not in ['admin', 'rh_manager', 'rh_analyst']:
        return HttpResponseForbidden("Acesso negado")
```

---

### 4. **contract_officer** - Fiscal de Contrato

**Acesso:**
- ✅ Visualizar colaboradores
- ✅ Registrar ocorrências em contratos
- ✅ Acompanhar status de contratos

**Restrições:**
- ❌ Não pode editar contratos
- ❌ Não pode editar dados de colaboradores
- ❌ Acesso exclusivo ao módulo de contratos

---

### 5. **employee** - Colaborador

**Acesso:**
- ✅ Visualizar/atualizar dados pessoais
- ✅ Upload/visualizar documentos pessoais
- ✅ Criar solicitações internas (férias, afastamento)
- ✅ Acompanhar status de solicitações
- ✅ Receber notificações

**Restrições:**
- ❌ Não pode acessar módulo de recrutamento
- ❌ Não pode ver dados de outros colaboradores
- ❌ Não pode aprovar nada

**Exemplo:**
```python
@login_required
def document_list(request):
    if request.user.role in ['admin', 'rh_manager', 'rh_analyst']:
        documents = Document.objects.all()
    else:
        documents = Document.objects.filter(user=request.user)
```

---

### 6. **candidate** - Candidato

**Acesso:**
- ✅ Cadastro e envio de currículo
- ✅ Candidatura a vagas
- ✅ Acompanhamento de status
- ✅ Recebimento de convites/avisos
- ✅ Realização de testes

**Restrições:**
- ❌ Não pode ver outras candidaturas
- ❌ Não pode editar vagas
- ❌ Acesso apenas ao portal público

---

## 🛡️ Implementação

### Em Views

Cada view valida o role do usuário:

```python
def can_edit_job(user):
    """Verificação centralizada de permissão."""
    return user.role in ['admin', 'rh_manager']

@login_required
def job_create(request):
    if not can_edit_job(request.user):
        return HttpResponseForbidden("Acesso negado")
    # ... lógica da view
```

### Em Templates

Condicional de elementos por role:

```html
<!-- Mostrar botão apenas para admin e rh_manager -->
{% if user.role in 'admin|rh_manager' %}
    <a href="{% url 'recruitment:job_create' %}" class="btn btn-primary">
        + Nova Vaga
    </a>
{% endif %}

<!-- Menu lateral dinâmico -->
{% if user.role in 'admin|rh_manager|rh_analyst' %}
    <li><a href="{% url 'recruitment:job_list' %}">Vagas</a></li>
{% endif %}
```

### Em Middleware

Log de todas as ações para auditoria:

```python
class AuditLoggingMiddleware:
    def __call__(self, request):
        response = self.get_response(request)
        
        # Log login
        if request.path == '/accounts/login/' and response.status_code == 302:
            log_action(
                request.user, 'login', 'User', 
                request.user.id, request.user.username
            )
        
        return response
```

---

## 📊 Matriz de Permissões

| Ação | Admin | RH Gestor | RH Analista | Fiscal | Colaborador | Candidato |
|------|-------|-----------|-------------|--------|------------|-----------|
| Criar Vaga | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Aprovar Vaga | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Registrar Candidatura | ✅ | ✅ | ✅ | ❌ | ❌ | ✅ |
| Mudar Status Candidatura | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| Criar Onboarding | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ |
| Registrar Ocorrência | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ |
| Aprovar Solicitação | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| Criar Solicitação | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ |
| Upload Documento | ✅ | ✅ | ✅ | ❌ | ✅ | ❌ |
| Ver Auditoria | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Editar Parâmetros | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| Gerenciar Usuários | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |

---

## 🔐 Boas Práticas Implementadas

### 1. **Verificação em Multiple Layers**

```python
# 1. Decorator de login
@login_required

# 2. Verificação de role na view
if request.user.role != 'admin':
    return HttpResponseForbidden()

# 3. Verificação em template
{% if user.role == 'admin' %}
```

### 2. **Isolamento de Dados**

```python
# Colaboradores veem apenas seus documentos
documents = Document.objects.filter(user=request.user)

# RH vê todos
if request.user.role in ['admin', 'rh_manager', 'rh_analyst']:
    documents = Document.objects.all()
```

### 3. **Logging de Tudo**

```python
log_action(
    user=request.user,
    action='create',
    entity='Job',
    entity_id=job.id,
    entity_name=job.title,
    new_values={'title': job.title, 'department': job.department.name}
)
```

### 4. **Tratamento de Erros**

```python
try:
    job = Job.objects.get(pk=pk)
except Job.DoesNotExist:
    log_action(user, 'view', 'Job', pk, 'NOT_FOUND')
    raise Http404("Vaga não encontrada")
```

---

## 🚀 Extensão: Adicionando Novo Perfil

### Passo 1: Adicionar Choice em User

```python
# app/accounts/models.py
class User(AbstractUser):
    ROLE_CHOICES = (
        # ... roles existentes
        ('recruiter', 'Recrutador Externo'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
```

### Passo 2: Migração

```bash
python manage.py makemigrations
python manage.py migrate
```

### Passo 3: Adicionar Verificação em View

```python
def job_detail(request, pk):
    if request.user.role not in ['admin', 'rh_manager', 'rh_analyst', 'recruiter']:
        return HttpResponseForbidden()
    # ...
```

### Passo 4: Atualizar Template

```html
{% if user.role in 'admin|rh_manager|rh_analyst|recruiter' %}
    <!-- conteúdo -->
{% endif %}
```

### Passo 5: Seed Dados

```python
# Atualizar seed_initial_data.py
test_users = [
    # ...
    {'username': 'recruiter', 'email': 'recruiter@dss.local', 'password': 'recruiter123', 'role': 'recruiter', 'name': 'Recrutador Externo'},
]
```

---

## 📋 Checklist de Segurança

- [x] Todos as views têm `@login_required`
- [x] Todas as views verificam `role`
- [x] Dados isolados por usuário quando apropriado
- [x] Auditoria em ações críticas
- [x] Templates com condicional de role
- [x] Mensagens de erro genéricas (não expõem estrutura)
- [x] HTTPS recomendado em produção
- [x] CSRF protection em formulários

---

## 🔧 Testes de Segurança

### Teste Manual

```bash
# Login como collaborator
# Tentar acessar /recruitment/jobs/create/
# Deve retornar 403 Forbidden

# Login como rh_manager
# Acessar /recruitment/jobs/create/
# Deve funcionar normalmente
```

### Teste Automatizado (Exemplo)

```python
# tests.py
from django.test import TestCase, Client

class RBACTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user('test', 'test@test.com', 'pass', role='employee')
    
    def test_employee_cannot_create_job(self):
        self.client.login(username='test', password='pass')
        response = self.client.get('/recruitment/jobs/create/')
        self.assertEqual(response.status_code, 403)
```

---

**Versão:** 1.0.0  
**Última atualização:** 2025-01-01  
**Status:** ✅ Implementado
