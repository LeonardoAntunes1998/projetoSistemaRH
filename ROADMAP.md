# 🗺️ ROADMAP - Sistema de RH DSS

Plano de desenvolvimento, features planejadas e timeline.

---

## 📊 Status Geral do Projeto

```
v1.0.0 MVP ████████████████████ 100% ✅ (Atual)
v1.1.0 API ███████░░░░░░░░░░░░░  35% ⏳ (Q1 2024)
v1.2.0 Email ██░░░░░░░░░░░░░░░░░  10% ⏳ (Q2 2024)
v2.0.0 Advanced ░░░░░░░░░░░░░░░░░░░   0% 📋 (Q4 2024)
```

---

## 🚀 Próximas Versões

### ✅ v1.0.0 (Atual) - MVP Completo

**Status**: 🟢 LANÇADO (Janeiro 2024)

**Entregáveis:**
- ✅ 9 apps Django modularizados
- ✅ 30+ models com UUID
- ✅ RBAC com 6 roles
- ✅ 40+ views com templates
- ✅ Docker + PostgreSQL + Nginx
- ✅ Auditoria completa
- ✅ Webhooks N8N
- ✅ Documentação (2000+ linhas)

**Features:**
- ✅ Recrutamento (vagas → candidatos → entrevistas)
- ✅ Onboarding com checklists
- ✅ Gestão de documentos
- ✅ Solicitações internas (férias, etc)
- ✅ Contratos e ocorrências
- ✅ Auditoria completa

---

### 🔲 v1.1.0 - REST API

**Status**: 🟡 EM PLANEJAMENTO (Q1 2024)

**Timeline**: Janeiro - Março 2024

**Features:**

#### API REST com DRF

```
GET    /api/v1/jobs/                  # Listar vagas
POST   /api/v1/jobs/                  # Criar vaga
GET    /api/v1/jobs/{id}/             # Detalhe
PUT    /api/v1/jobs/{id}/             # Atualizar
DELETE /api/v1/jobs/{id}/             # Deletar

GET    /api/v1/candidates/            # Listar candidatos
GET    /api/v1/applications/          # Listar candidaturas
POST   /api/v1/applications/{id}/approve/
POST   /api/v1/applications/{id}/reject/

GET    /api/v1/documents/             # Meus documentos
POST   /api/v1/documents/             # Upload
PATCH  /api/v1/documents/{id}/validate/

GET    /api/v1/requests/              # Minhas solicitações
POST   /api/v1/requests/              # Criar solicitação
POST   /api/v1/requests/{id}/approve/

GET    /api/v1/contracts/             # Listar contratos
POST   /api/v1/contracts/{id}/occurrences/

GET    /api/v1/audit-logs/            # Logs (admin only)
GET    /api/v1/integrations/          # Listar webhooks
GET    /api/v1/integrations/{id}/logs/
```

#### Autenticação Token

```python
POST /api/v1/auth/token/
{
  "username": "admin",
  "password": "admin123"
}

Response:
{
  "token": "abc123..."
}
```

#### Paginação & Filtros

```
GET /api/v1/jobs/?page=2&limit=20
GET /api/v1/jobs/?status=open&department=uuid
GET /api/v1/candidates/?search=João
```

#### Documentação Automática

```
GET /api/v1/docs/          # Swagger UI
GET /api/v1/schema/        # OpenAPI schema
```

**Commit Estimate**: 50-100 commits

**PR Size**: 2000-3000 linhas

**Breaking Changes**: Nenhum (backward compatible)

---

### 🔲 v1.2.0 - Email & Notificações

**Status**: 🟡 PLANEJADO (Q2 2024)

**Timeline**: Abril - Junho 2024

**Features:**

#### Email Configuration

```python
# settings.py
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.seu-email.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'noreply@seu-dominio.com'
EMAIL_HOST_PASSWORD = '...'
```

#### Templates de Email

- ✉️ Vaga criada (notifica RH)
- ✉️ Candidatura recebida (notifica RH)
- ✉️ Entrevista agendada (notifica candidato)
- ✉️ Resultado de entrevista (aprovado/rejeitado)
- ✉️ Documento validado
- ✉️ Solicitação aprovada/rejeitada
- ✉️ Onboarding iniciado
- ✉️ Resumo diário para managers

#### Notificações In-App

- 🔔 Toast notifications
- 🔔 Email notifications
- 🔔 SMS (futuro)

#### Agendamento de Emails

```python
# Usar celery para envios assíncronos
send_email_async.delay(user_id, template, context)
```

**Estimate**: 30-50 commits

---

### 🔲 v1.3.0 - Frontend Melhorado

**Status**: 🟡 PLANEJADO (Q2 2024)

**Timeline**: Maio - Junho 2024

**Features:**

#### UI/UX Improvements

- 🎨 Dark mode
- 🎨 Font Awesome icons
- 🎨 Modal dialogs
- 🎨 Spinners/loading
- 🎨 Toast notifications

#### Gráficos & Analytics

```html
<canvas id="recruitment-funnel"></canvas>

// Chart.js
const ctx = document.getElementById('recruitment-funnel');
new Chart(ctx, {
  type: 'bar',
  data: {
    labels: ['Vagas', 'Candidatos', 'Entrevistas', 'Aprovados'],
    datasets: [{
      label: 'Recrutamento',
      data: [10, 50, 20, 5]
    }]
  }
});
```

#### Relatórios Básicos

- 📊 Recrutamento (funnel, tempo médio)
- 📊 Documentos (compliance, expiração)
- 📊 Solicitações (por tipo, aprovação)
- 📊 Onboarding (progresso)

**Estimate**: 40-60 commits

---

### 🔲 v2.0.0 - Features Avançadas

**Status**: 🔴 FUTURO (Q4 2024)

**Timeline**: Outubro - Dezembro 2024

**BREAKING CHANGES**: Sim, major version

**Features:**

#### GraphQL API

```graphql
query GetJobs {
  jobs(status: OPEN, limit: 10) {
    id
    title
    department {
      name
    }
    applicationsCount
  }
}

mutation CreateJob($input: JobInput!) {
  createJob(input: $input) {
    id
    title
  }
}
```

#### WebSocket Real-time

```python
# Atualizações em tempo real
# - Nova candidatura chega
# - Solicitação aprovada
# - Documento validado

from channels.generic.websocket import AsyncWebsocketConsumer

class NotificationConsumer(AsyncWebsocketConsumer):
    async def receive(self, text_data):
        # Broadcast notification
        await self.channel_layer.group_send(
            'notifications',
            {'type': 'send_notification'}
        )
```

#### Workflow Builder Visual

```
UI visual para criar workflows:
┌─────────┐     ┌──────────┐     ┌──────────┐
│  Vaga   │────→│Triagem CV│────→│Entrevista│
│ Criada  │     │Automática│     │Agendada  │
└─────────┘     └──────────┘     └──────────┘
```

#### Machine Learning

```python
# Matcher de candidato → vaga
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cosine_similarity import cosine_similarity

def match_candidate_to_job(candidate, job):
    # Score 0-100
    # Usado para sugerir vagas
    return score
```

#### Portal do Candidato

```
/candidato/
├─ Perfil
├─ Histórico de candidaturas
├─ Entrevistas agendadas
├─ Documentos
└─ Mensagens com RH
```

#### Portal do Colaborador

```
/colaborador/
├─ Dashboard pessoal
├─ Documentos pessoais
├─ Solicitações (férias, etc)
├─ Histórico de onboarding
├─ Benefícios
└─ Contracheque (futuro)
```

#### OAuth2 / SAML Integration

```python
# Login via Google, Microsoft, LDAP
AUTHENTICATION_BACKENDS = [
    'social_core.backends.google.GoogleOAuth2',
    'social_core.backends.microsoft.MicrosoftOAuth2',
    'django_auth_ldap.backend.LDAPBackend',
]
```

#### Compliance & GDPR

```python
# Direito ao esquecimento
# Exportar dados pessoais
# Retention policies
```

**Estimate**: 150+ commits

**PR Size**: 5000+ linhas

---

## 📅 Roadmap Timeline

```
2024
│
├─ Jan: v1.0.0 MVP (LANÇADO) ✅
│       └─ Recrutamento básico
│       └─ Documentos
│       └─ Solicitações
│       └─ Contratos
│       └─ Docker
│
├─ Feb-Mar: v1.1.0 API ⏳
│       └─ REST API completa
│       └─ Autenticação Token
│       └─ Swagger/ReDoc
│
├─ Apr-Jun: v1.2.0 & v1.3.0 📋
│       ├─ Email & notificações
│       └─ Frontend melhorado
│       └─ Gráficos & relatórios
│
├─ Jul-Sep: Bug fixes & otimização
│       └─ Performance tuning
│       └─ Security hardening
│
└─ Oct-Dec: v2.0.0 Advanced 📋
        └─ GraphQL
        └─ WebSocket
        └─ Workflow builder
        └─ ML matching
        └─ Portais externas
        └─ OAuth2/SAML
        └─ GDPR
```

---

## 🎯 Roadmap por Tema

### Autenticação & Segurança

```
v1.0.0 ████████████  Session auth, RBAC
v1.1.0 ████████████  + Token auth
v1.2.0 ████░░░░░░░░  + 2FA (planejado)
v2.0.0 ████████████  + OAuth2, SAML
```

### APIs

```
v1.0.0 ░░░░░░░░░░░░  Views apenas
v1.1.0 ████████████  + REST API
v1.2.0 ████████████  + Webhooks
v2.0.0 ████████████  + GraphQL
```

### Real-time

```
v1.0.0 ░░░░░░░░░░░░  Nada
v1.1.0 ░░░░░░░░░░░░  (não incluído)
v1.2.0 ░░░░░░░░░░░░  (não incluído)
v2.0.0 ████████████  WebSocket
```

### Inteligência

```
v1.0.0 ░░░░░░░░░░░░  Nada
v1.1.0 ░░░░░░░░░░░░  (não incluído)
v1.2.0 ░░░░░░░░░░░░  (não incluído)
v2.0.0 ████░░░░░░░░  ML matching (planejado)
```

### Relatórios

```
v1.0.0 ░░░░░░░░░░░░  Dashboard básico
v1.1.0 ░░░░░░░░░░░░  (não incluído)
v1.2.0 ████████░░░░  Relatórios básicos
v2.0.0 ████████████  BI avançada
```

---

## 🔧 Tecnologias Planejadas

### v1.1.0 (API)
- Django REST Framework
- drf-spectacular (Swagger/OpenAPI)

### v1.2.0 (Email & Frontend)
- Celery (async tasks)
- Font Awesome
- Chart.js

### v1.3.0 (Relatórios)
- Pandas
- Matplotlib
- ReportLab (PDF export)

### v2.0.0 (Advanced)
- Graphene (GraphQL)
- Django Channels (WebSocket)
- scikit-learn (ML)
- Casl (authorization)

---

## 💡 Ideias Futuras (Não Comprometidas)

### Mobile App
```
React Native / Flutter app com:
- Login
- Ver candidaturas (se candidato)
- Enviar documentos
- Ver solicitações
```

### PWA (Progressive Web App)
```
Instalável em smartphone
- Offline support
- Push notifications
- Home screen icon
```

### Integrações Externas
```
- Slack notifications
- Google Calendar sync
- Salesforce CRM sync
- LinkedIn integration
```

### Analytics Avançada
```
- Data warehouse (Snowflake/BigQuery)
- BI tool (Tableau, Power BI)
- Preditivo (Churn, promotion likelihood)
```

---

## ✋ Como Influenciar o Roadmap

### 1. Feature Request

Crie GitHub Issue com:
- Descrição clara
- Por quê é importante?
- Caso de uso
- Exemplos

### 2. Votação

Reaja em issues com 👍 para votar

### 3. Discussão

Abra GitHub Discussion para debater

### 4. Contribuição

Quer ajudar? Veja [CONTRIBUTING.md](CONTRIBUTING.md)

---

## 🐛 Bug Fixes vs Features

### Prioridade

```
Security bugs        → ASAP (hotfix)
Critical bugs        → Próximo patch
Major bugs           → Próximo minor
Enhancement request  → Próximo release
```

### SLA (Service Level Agreement)

| Severidade | Resposta | Fix |
|-----------|----------|-----|
| Critical | 4h | 24h |
| High | 8h | 48h |
| Medium | 24h | 1 semana |
| Low | 48h | 2 semanas |

---

## 📊 Metrics & KPIs

Rastreamos:

- 📈 Downloads/deployments
- 📈 Users ativos
- 📈 Issues resolvidas
- 📈 Tempo médio de resposta
- 📈 Uptime (99%+ target)
- 📈 Performance (p95 < 500ms)

---

## 🤝 Colaboradores Bem-vindo

Áreas para contribuir:

- ✅ Bug fixes (sempre bem-vindo!)
- ✅ Melhorias de performance
- ✅ Melhorias de documentação
- ✅ Testes unitários/integração
- ✅ Tradução (i18n)
- ✅ Features em discussão

Veja [CONTRIBUTING.md](CONTRIBUTING.md) para detalhes

---

## 📞 Feedback

Quer comentar sobre o roadmap?

- GitHub Issues: Feature requests
- Discussions: Ideias e debate
- Email: roadmap@seu-dominio.com

---

**Última atualização**: Janeiro de 2024

**Próxima atualização**: Março 2024

**Versão do Roadmap**: 1.0

*Roadmap sujeito a mudanças. Prioridades podem ser ajustadas baseado em feedback da comunidade.*

---

## 🏁 Goal Final

> Criar o melhor sistema de RH open-source para médias empresas, com:
> - ✅ Recrutamento robusto
> - ✅ Gestão de documentos
> - ✅ Workflow de aprovações
> - ✅ Auditoria completa
> - ✅ APIs modernas
> - ✅ Analytics avançada
> - ✅ Integrações fáceis
> - ✅ UX excelente

**Target**: v2.0.0 em Q4 2024

*Vamos lá! 🚀*
