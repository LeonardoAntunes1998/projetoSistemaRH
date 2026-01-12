# 🔧 CONTRIBUTING - Sistema de RH DSS

Guia para contribuir, estender e melhorar o sistema.

---

## 📋 Estrutura de Projeto

```
projetoSistemaRH/
├── config/              # Configuração Django central
│   ├── settings.py     # Settings + apps + database
│   ├── urls.py         # URL routing principal
│   └── wsgi.py         # WSGI para produção
├── app/                # Apps Django modularizados
│   ├── accounts/       # Autenticação e usuários
│   ├── org/           # Organização (depts, cargos, etc)
│   ├── recruitment/    # Recrutamento (vagas, candidatos)
│   ├── onboarding/     # Integração de novos hires
│   ├── documents/      # Gestão de documentos
│   ├── requests/       # Solicitações internas
│   ├── contracts/      # Contratos e ocorrências
│   ├── auditing/       # Logs de auditoria
│   ├── integrations/   # Integrações (N8N, webhooks)
│   └── core/          # Dashboard e views comuns
├── templates/          # HTML por app
├── static/            # CSS, JS, imagens
├── media/             # Uploads de usuários
├── docker-compose.yml # Orquestração Docker
├── Dockerfile         # Build de imagem
├── nginx.conf         # Reverse proxy
├── requirements.txt   # Dependências Python
├── manage.py          # CLI Django
└── README.md          # Documentação principal
```

---

## 🎯 Fluxo de Desenvolvimento

### 1. Setup Local

```bash
# Clone ou entre no diretório
cd projetoSistemaRH

# Crie virtual env
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instale dependências
pip install -r requirements.txt

# Configure .env
cp .env.example .env.local

# Migrations
python manage.py migrate

# Seed dados
python manage.py seed_initial_data

# Inicie servidor
python manage.py runserver
```

### 2. Crie uma Branch

```bash
git checkout -b feature/meu-recurso
# ou
git checkout -b fix/bug-corrigido
# ou
git checkout -b docs/melhorias-doc
```

### 3. Faça suas Mudanças

Veja seções abaixo para padrões específicos.

### 4. Teste Localmente

```bash
# Verifique sintaxe
python manage.py check

# Run migrations check
python manage.py migrate --plan

# Run testes (futuro)
python manage.py test app.accounts
```

### 5. Commit com Mensagem Clara

```bash
git add .
git commit -m "feat: Adicionar nova feature X"
git commit -m "fix: Corrigir bug em Y"
git commit -m "docs: Atualizar README"
git commit -m "refactor: Melhorar código Z"
```

### 6. Push e Pull Request

```bash
git push origin feature/meu-recurso

# Abrir PR no GitHub com:
# - Descrição clara
# - Screenshots (se UI)
# - Verificação de todos os checks
```

---

## ⚙️ Padrões de Código

### Models

```python
# app/meu_app/models.py
from django.db import models
from django.contrib.auth.models import AbstractUser
import uuid

class MinhaEntidade(models.Model):
    """Descrição breve do modelo."""
    
    # UUID como PK
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Campos principais
    nome = models.CharField(max_length=255)
    descricao = models.TextField(blank=True)
    
    # Relacionamentos
    usuario = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    departamento = models.ForeignKey('org.Department', on_delete=models.PROTECT)
    
    # Campos de controle
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['usuario', '-created_at']),
        ]
    
    def __str__(self):
        return self.nome
```

**Checklist:**
- ✅ UUID como primary_key
- ✅ Descrição em docstring
- ✅ Campos necessários
- ✅ Relacionamentos com on_delete
- ✅ Timestamps (created_at, updated_at)
- ✅ Índices para queries frequentes
- ✅ __str__ retorna nome legível
- ✅ Meta.ordering para consistência

### Views

```python
# app/meu_app/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import MinhaEntidade

@login_required
def minha_lista(request):
    """Lista todas as entidades."""
    # 1. Verificar permissão
    if request.user.role not in ['admin', 'rh_manager']:
        return HttpResponseForbidden()
    
    # 2. Query
    entidades = MinhaEntidade.objects.filter(is_active=True)
    
    # 3. Filtros
    if 'search' in request.GET:
        entidades = entidades.filter(nome__icontains=request.GET['search'])
    
    # 4. Contexto
    context = {
        'entidades': entidades,
        'title': 'Minhas Entidades'
    }
    
    return render(request, 'meu_app/lista.html', context)

@login_required
def minha_detalhe(request, pk):
    """Detalhe de uma entidade."""
    # 1. Buscar objeto
    entidade = get_object_or_404(MinhaEntidade, pk=pk)
    
    # 2. Verificar permissão
    if request.user.role not in ['admin', 'rh_manager']:
        if entidade.usuario != request.user:
            return HttpResponseForbidden()
    
    context = {'entidade': entidade}
    return render(request, 'meu_app/detalhe.html', context)

@login_required
def minha_criar(request):
    """Criar nova entidade."""
    # Verificar permissão
    if request.user.role not in ['admin', 'rh_manager']:
        return HttpResponseForbidden()
    
    if request.method == 'POST':
        # Processar form
        entidade = MinhaEntidade(
            nome=request.POST['nome'],
            descricao=request.POST['descricao'],
            usuario=request.user
        )
        entidade.save()
        return redirect('meu_app:detalhe', pk=entidade.pk)
    
    return render(request, 'meu_app/criar.html')
```

**Checklist:**
- ✅ @login_required obrigatório
- ✅ Verificar role/permissão no início
- ✅ get_object_or_404 para segurança
- ✅ Docstring explicando a view
- ✅ Tratamento de POST vs GET
- ✅ Context com dados para template
- ✅ Redirect após sucesso

### Templates

```html
{% extends 'base.html' %}
{% load static %}

{% block title %}
Minhas Entidades - Sistema RH DSS
{% endblock %}

{% block content %}
<div class="container">
    <div class="row">
        <div class="col-md-12">
            <h1>Minhas Entidades</h1>
            
            <!-- Filtro -->
            <form method="get" class="mb-3">
                <input type="text" name="search" placeholder="Buscar..." 
                       value="{{ request.GET.search }}" class="form-control">
            </form>
            
            <!-- Botão Novo -->
            {% if user.role in 'admin|rh_manager' %}
            <a href="{% url 'meu_app:criar' %}" class="btn btn-primary mb-3">
                + Nova Entidade
            </a>
            {% endif %}
            
            <!-- Tabela -->
            <table class="table table-striped">
                <thead>
                    <tr>
                        <th>Nome</th>
                        <th>Descrição</th>
                        <th>Usuário</th>
                        <th>Criado em</th>
                        <th>Ações</th>
                    </tr>
                </thead>
                <tbody>
                    {% for entidade in entidades %}
                    <tr>
                        <td>{{ entidade.nome }}</td>
                        <td>{{ entidade.descricao|truncatewords:10 }}</td>
                        <td>{{ entidade.usuario.username }}</td>
                        <td>{{ entidade.created_at|date:"d/m/Y H:i" }}</td>
                        <td>
                            <a href="{% url 'meu_app:detalhe' entidade.pk %}" 
                               class="btn btn-sm btn-info">Ver</a>
                            {% if user.role in 'admin|rh_manager' %}
                            <a href="{% url 'meu_app:editar' entidade.pk %}" 
                               class="btn btn-sm btn-warning">Editar</a>
                            <form method="post" action="{% url 'meu_app:deletar' entidade.pk %}" 
                                  style="display:inline;">
                                {% csrf_token %}
                                <button type="submit" class="btn btn-sm btn-danger" 
                                        onclick="return confirm('Tem certeza?')">Deletar</button>
                            </form>
                            {% endif %}
                        </td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="5" class="text-center">Nenhuma entidade encontrada</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}

{% block extra_js %}
<script>
    // Seus scripts aqui
</script>
{% endblock %}
```

**Checklist:**
- ✅ Extends base.html
- ✅ Block title, content, extra_js
- ✅ Bootstrap classes (container, row, col, table, btn)
- ✅ {% url %} reverse lookup
- ✅ Filtro de permissão por role
- ✅ CSRF token em forms
- ✅ Mensagens de erro/sucesso (futuro)

### URLs

```python
# app/meu_app/urls.py
from django.urls import path
from . import views

app_name = 'meu_app'

urlpatterns = [
    path('', views.minha_lista, name='lista'),
    path('<uuid:pk>/', views.minha_detalhe, name='detalhe'),
    path('criar/', views.minha_criar, name='criar'),
    path('<uuid:pk>/editar/', views.minha_editar, name='editar'),
    path('<uuid:pk>/deletar/', views.minha_deletar, name='deletar'),
]
```

**Checklist:**
- ✅ app_name para reverse lookups
- ✅ UUIDs em URLs
- ✅ Nomes descritivos (name=)

---

## 🆕 Adicionar Novo Recurso (Passo a Passo)

### Exemplo: Criar app "Benefícios"

#### 1. Criar app

```bash
python manage.py startapp benefits app/benefits
```

#### 2. Criar model

```python
# app/benefits/models.py
from django.db import models
import uuid

class Benefit(models.Model):
    TYPES = [
        ('health', 'Saúde'),
        ('dental', 'Odonto'),
        ('vision', 'Oftalmológico'),
        ('transport', 'Vale transporte'),
        ('meal', 'Vale refeição'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=20, choices=TYPES)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class EmployeeBenefit(models.Model):
    employee = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    benefit = models.ForeignKey(Benefit, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    coverage_percentage = models.IntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('employee', 'benefit', 'start_date')
    
    def __str__(self):
        return f"{self.employee.username} - {self.benefit.name}"
```

#### 3. Registrar app em settings.py

```python
# config/settings.py
INSTALLED_APPS = [
    ...
    'app.benefits',
]
```

#### 4. Criar views

```python
# app/benefits/views.py
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Benefit, EmployeeBenefit

@login_required
def benefits_list(request):
    if request.user.role not in ['admin', 'rh_manager']:
        return HttpResponseForbidden()
    
    benefits = Benefit.objects.filter(is_active=True)
    context = {'benefits': benefits}
    return render(request, 'benefits/list.html', context)
```

#### 5. Criar URLs

```python
# app/benefits/urls.py
from django.urls import path
from . import views

app_name = 'benefits'

urlpatterns = [
    path('', views.benefits_list, name='list'),
]
```

#### 6. Incluir em config/urls.py

```python
# config/urls.py
urlpatterns = [
    ...
    path('benefits/', include('app.benefits.urls')),
]
```

#### 7. Criar template

```html
<!-- templates/benefits/list.html -->
{% extends 'base.html' %}

{% block content %}
<h1>Benefícios</h1>
<table class="table">
    <thead>
        <tr>
            <th>Nome</th>
            <th>Tipo</th>
            <th>Descrição</th>
            <th>Status</th>
        </tr>
    </thead>
    <tbody>
        {% for benefit in benefits %}
        <tr>
            <td>{{ benefit.name }}</td>
            <td>{{ benefit.get_type_display }}</td>
            <td>{{ benefit.description }}</td>
            <td>{% if benefit.is_active %}✅{% else %}❌{% endif %}</td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% endblock %}
```

#### 8. Migrations

```bash
python manage.py makemigrations benefits
python manage.py migrate benefits
```

#### 9. Registrar no admin (opcional)

```python
# app/benefits/admin.py
from django.contrib import admin
from .models import Benefit, EmployeeBenefit

@admin.register(Benefit)
class BenefitAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'is_active')
    list_filter = ('type', 'is_active')
    search_fields = ('name',)

@admin.register(EmployeeBenefit)
class EmployeeBenefitAdmin(admin.ModelAdmin):
    list_display = ('employee', 'benefit', 'start_date', 'coverage_percentage')
    list_filter = ('benefit__type', 'start_date')
    search_fields = ('employee__username',)
```

---

## 🧪 Testes (Futuro)

### Estrutura de Testes

```python
# app/benefits/tests.py
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Benefit, EmployeeBenefit

User = get_user_model()

class BenefitTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            role='employee'
        )
        self.benefit = Benefit.objects.create(
            name='Saúde',
            type='health',
            description='Plano de saúde'
        )
    
    def test_benefit_creation(self):
        self.assertEqual(self.benefit.name, 'Saúde')
        self.assertTrue(self.benefit.is_active)
    
    def test_employee_benefit_creation(self):
        from datetime import date
        emp_benefit = EmployeeBenefit.objects.create(
            employee=self.user,
            benefit=self.benefit,
            start_date=date.today()
        )
        self.assertEqual(emp_benefit.coverage_percentage, 100)
```

### Rodar Testes

```bash
python manage.py test app.benefits
python manage.py test --keepdb  # Reutilizar banco
python manage.py test app.benefits.tests.BenefitTestCase -v 2
```

---

## 📦 Dependências

### Adicionar nova dependência

```bash
pip install nome-pacote
pip freeze > requirements.txt
```

### Atualizar Dockerfile

Se a dependência precisar de sistema de build:

```dockerfile
RUN apt-get install -y build-essential
```

---

## 🐛 Debug

### Django Debug Toolbar

```python
# settings.py
if DEBUG:
    INSTALLED_APPS += ['debug_toolbar']
    MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware']
    INTERNAL_IPS = ['127.0.0.1']
```

### Shell Django

```bash
python manage.py shell
```

```python
from app.benefits.models import Benefit
Benefit.objects.all()
# <QuerySet [<Benefit: Saúde>]>

benefit = Benefit.objects.first()
benefit.name  # 'Saúde'
benefit.save()
```

### Logs

```python
import logging
logger = logging.getLogger(__name__)

logger.info('Criando benefício')
logger.error('Erro ao buscar benefício')
```

---

## 📝 Documentação

### Atualizar MODELS.md

Ao adicionar novo model:

```markdown
### Benefit

Representa benefício da empresa.

| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | UUID | Identificador único |
| name | CharField(255) | Nome do benefício |
| type | CharField | Tipo (health, dental, vision, transport, meal) |
| description | TextField | Descrição detalhada |
| is_active | BooleanField | Se benefício está ativo |
| created_at | DateTimeField | Data de criação |
```

### Atualizar README.md

```markdown
## Benefícios

Gerencie benefícios dos colaboradores.

- **URL**: /benefits/
- **Roles**: admin, rh_manager
- **Funcionalidades**: Criar benefício, atribuir a funcionário
```

---

## ✅ Checklist de Contribuição

- [ ] Fork/branch criada
- [ ] Código segue padrões (PEP8, Django conventions)
- [ ] Models com UUID + timestamps
- [ ] Views com @login_required + role check
- [ ] Templates com Bootstrap + herança
- [ ] URLs com app_name + reverse
- [ ] Migrations criadas: `makemigrations` + `migrate`
- [ ] Testes escritos (futuro)
- [ ] Documentação atualizada (MODELS.md, README.md)
- [ ] Sem erros: `python manage.py check`
- [ ] commit com mensagem clara
- [ ] Push e PR aberto

---

## 🤝 Code Review

Seu PR será revisado em:

1. **Padrões**: Segue convenções do projeto?
2. **Segurança**: RBAC aplicado? Validações?
3. **Performance**: Queries otimizadas? Índices?
4. **Testes**: Código testado?
5. **Docs**: Documentação clara?

---

## 🎓 Recursos Úteis

- [Django Docs](https://docs.djangoproject.com/)
- [Django Best Practices](https://django-best-practices.readthedocs.io/)
- [PEP8 Style Guide](https://pep8.org/)
- [Bootstrap 5](https://getbootstrap.com/docs/5.0/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)

---

**Happy coding! 🚀**

*Dúvidas? Abra uma issue ou discussion no repositório.*
