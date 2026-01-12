# 📊 Modelos (Models) - Sistema de RH DSS

Este documento lista todos os modelos (tabelas) do banco de dados com seus campos e relacionamentos.

---

## 🔐 Accounts (Autenticação e Usuários)

### `User` (Custom Auth)
Usuário customizado estendendo Django AbstractUser.

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | UUID | Chave primária |
| `username` | String (150) | Nome de usuário único |
| `email` | Email | Email único |
| `first_name` | String (150) | Primeiro nome |
| `last_name` | String (150) | Sobrenome |
| `password` | String | Hash da senha |
| `role` | Choice | [admin, rh_manager, rh_analyst, contract_officer, employee, candidate] |
| `phone` | String (20) | Telefone |
| `document_number` | String (20) | CPF/RG (único) |
| `profile_picture` | Image | Foto do perfil |
| `is_active` | Boolean | Ativo/Inativo |
| `is_staff` | Boolean | É staff |
| `is_superuser` | Boolean | É superuser |
| `created_at` | DateTime | Data de criação |
| `updated_at` | DateTime | Data de atualização |

### `Profile`
Dados pessoais expandidos do usuário.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `user` | OneToOne | → User |
| `department` | ForeignKey | → Department (nullable) |
| `manager` | ForeignKey | → User (manager, nullable) |
| `birth_date` | Date | Data nascimento |
| `address` | Text | Endereço |
| `city` | String (100) | Cidade |
| `state` | String (2) | Estado (UF) |
| `zip_code` | String (10) | CEP |
| `bank_account` | String (100) | Conta bancária |
| `notes` | Text | Anotações |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

### `Permission`
Permissões customizadas do sistema.

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | UUID | Chave primária |
| `name` | String (100) | Nome da permissão |
| `description` | Text | Descrição |
| `category` | Choice | [users, org, recruitment, onboarding, documents, requests, contracts, auditing] |
| `code` | String (50) | Código único |
| `created_at` | DateTime | Data criação |

### `RolePermission`
Mapeamento Role ↔ Permission para RBAC.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `role` | Choice | [admin, rh_manager, etc] |
| `permission` | ForeignKey | → Permission |
| `created_at` | DateTime | Data criação |
| **Unique** | - | (role, permission) |

---

## 🏢 Org (Estrutura Organizacional)

### `Department`
Departamentos da empresa.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `name` | String (100) | Nome único |
| `description` | Text | Descrição |
| `manager` | ForeignKey | → User (nullable) |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

### `JobPosition`
Cargos disponíveis.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `name` | String (150) | Nome único |
| `department` | ForeignKey | → Department |
| `description` | Text | Descrição |
| `requirements` | Text | Requisitos |
| `salary_min` | Decimal (10,2) | Salário mínimo |
| `salary_max` | Decimal (10,2) | Salário máximo |
| `is_active` | Boolean | Ativo/Inativo |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

### `Unit`
Unidades/filiais da empresa.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `name` | String (100) | Nome único |
| `city` | String (100) | Cidade |
| `state` | String (2) | Estado |
| `address` | Text | Endereço |
| `manager` | ForeignKey | → User (nullable) |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

### `DocumentType`
Tipos de documentos (CPF, RG, etc).

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | UUID | Chave primária |
| `name` | String (100) | Nome único |
| `code` | String (20) | Código único |
| `description` | Text | Descrição |
| `is_required` | Boolean | Obrigatório |
| `created_at` | DateTime | Data criação |

### `ProcessStage`
Etapas do processo de recrutamento.

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | UUID | Chave primária |
| `name` | String (100) | Nome |
| `order` | PositiveInt | Ordem (1, 2, 3...) |
| `description` | Text | Descrição |
| `is_active` | Boolean | Ativo/Inativo |
| `created_at` | DateTime | Data criação |
| **Unique** | - | (name, order) |

### `RequestType`
Tipos de solicitações internas.

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | UUID | Chave primária |
| `name` | String (100) | Nome único |
| `code` | String (20) | Código único |
| `description` | Text | Descrição |
| `requires_approval` | Boolean | Requer aprovação |
| `created_at` | DateTime | Data criação |

---

## 💼 Recruitment (Recrutamento)

### `Job`
Vagas abertas.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `title` | String (150) | Título |
| `position` | ForeignKey | → JobPosition |
| `department` | ForeignKey | → Department |
| `unit` | ForeignKey | → Unit |
| `description` | Text | Descrição |
| `requirements` | Text | Requisitos |
| `vacancy_count` | PositiveInt | Número de vagas |
| `status` | Choice | [draft, open, closed, suspended] |
| `created_by` | ForeignKey | → User |
| `approved_by` | ForeignKey | → User (nullable) |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |
| `approved_at` | DateTime | Data aprovação |

### `Candidate`
Candidatos (pessoas externas).

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `user` | OneToOne | → User (nullable) |
| `first_name` | String (100) | Primeiro nome |
| `last_name` | String (100) | Sobrenome |
| `email` | Email | Email único |
| `phone` | String (20) | Telefone |
| `document_number` | String (20) | CPF |
| `curriculum` | File | Currículo (PDF/DOC) |
| `profile_text` | Text | Resumo do candidato |
| `years_experience` | PositiveInt | Anos de experiência |
| `last_company` | String (200) | Última empresa |
| `tags` | String (500) | Tags separadas por vírgula |
| `priority` | PositiveInt | Prioridade (maior = mais importante) |
| `notes` | Text | Anotações |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

### `Application`
Candidaturas (Candidate → Job).

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `candidate` | ForeignKey | → Candidate |
| `job` | ForeignKey | → Job |
| `status` | Choice | [submitted, screening, interview_scheduled, interviewed, approved, rejected, on_hold, hired] |
| `current_stage` | ForeignKey | → ProcessStage (nullable) |
| `notes` | Text | Anotações |
| `rating` | PositiveInt | Avaliação (0-5) |
| `assigned_to` | ForeignKey | → User (nullable) |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |
| **Unique** | - | (candidate, job) |

### `Interview`
Entrevistas agendadas.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `application` | ForeignKey | → Application |
| `interview_type` | Choice | [phone, video, in_person, practical] |
| `scheduled_at` | DateTime | Horário agendado |
| `conducted_at` | DateTime | Horário realizado (nullable) |
| `interviewer` | ForeignKey | → User (nullable) |
| `location` | String (200) | Localização |
| `feedback` | Text | Feedback |
| `score` | PositiveInt | Pontuação (0-10) |
| `result` | Choice | [approved, rejected, pending] |
| `created_at` | DateTime | Data criação |

### `CandidateTest`
Testes/avaliações para candidatos.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `application` | ForeignKey | → Application |
| `title` | String (200) | Título do teste |
| `description` | Text | Descrição |
| `link` | URL | Link para o teste |
| `test_type` | String (50) | Tipo (questionnaire, etc) |
| `created_at` | DateTime | Data criação |
| `completed_at` | DateTime | Data conclusão (nullable) |
| `score` | Decimal (5,2) | Pontuação (nullable) |
| `status` | Choice | [pending, completed] |

---

## 🎯 Onboarding

### `OnboardingProcess`
Processo de onboarding para novos colaboradores.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `employee` | OneToOne | → User |
| `job` | ForeignKey | → Job (nullable) |
| `application` | ForeignKey | → Application (nullable) |
| `start_date` | Date | Data de início |
| `end_date` | Date | Data de término (nullable) |
| `status` | Choice | [pending, in_progress, completed, delayed] |
| `assigned_to` | ForeignKey | → User (nullable) |
| `notes` | Text | Anotações |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

### `OnboardingChecklist`
Checklists para o onboarding.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `process` | ForeignKey | → OnboardingProcess |
| `title` | String (200) | Título |
| `description` | Text | Descrição |
| `is_required` | Boolean | Obrigatório |
| `created_at` | DateTime | Data criação |

### `ChecklistItem`
Items individuais de um checklist.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `checklist` | ForeignKey | → OnboardingChecklist |
| `name` | String (200) | Nome |
| `description` | Text | Descrição |
| `responsible` | ForeignKey | → User (nullable) |
| `is_completed` | Boolean | Concluído |
| `completion_date` | DateTime | Data conclusão (nullable) |
| `notes` | Text | Anotações |
| `order` | PositiveInt | Ordem |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

---

## 📄 Documents

### `Document`
Documentos carregados (CPF, RG, etc).

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `user` | ForeignKey | → User |
| `document_type` | ForeignKey | → DocumentType |
| `file` | File | Arquivo |
| `is_valid` | Boolean | Válido |
| `status` | Choice | [pending, submitted, validated, rejected] |
| `expiration_date` | Date | Data expiração (nullable) |
| `notes` | Text | Anotações |
| `validated_by` | ForeignKey | → User (nullable) |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |
| **Unique** | - | (user, document_type) |

### `DocumentTemplate`
Modelos de documentos internos.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `name` | String (200) | Nome |
| `template_type` | Choice | [offer_letter, contract, nda, policy, checklist, other] |
| `content` | Text | Conteúdo (com {{placeholders}}) |
| `version` | PositiveInt | Versão |
| `is_active` | Boolean | Ativo |
| `created_by` | ForeignKey | → User (nullable) |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

---

## 📋 Requests (Solicitações Internas)

### `InternalRequest`
Solicitações de colaboradores (férias, afastamento, etc).

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `employee` | ForeignKey | → User |
| `request_type` | ForeignKey | → RequestType |
| `status` | Choice | [draft, submitted, approved, rejected, in_progress, completed] |
| `title` | String (200) | Título |
| `description` | Text | Descrição |
| `start_date` | Date | Data início (nullable) |
| `end_date` | Date | Data fim (nullable) |
| `days_requested` | PositiveInt | Dias solicitados (nullable) |
| `attachments` | File | Anexo (nullable) |
| `assigned_to` | ForeignKey | → User (nullable) |
| `approved_by` | ForeignKey | → User (nullable) |
| `rejection_reason` | Text | Motivo rejeição (nullable) |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |
| `submitted_at` | DateTime | Data envio (nullable) |
| `approved_at` | DateTime | Data aprovação (nullable) |

### `RequestApprovalFlow`
Fluxo de aprovação para solicitações.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `request` | ForeignKey | → InternalRequest |
| `approver` | ForeignKey | → User |
| `order` | PositiveInt | Ordem de aprovação |
| `status` | Choice | [pending, approved, rejected] |
| `notes` | Text | Anotações |
| `approved_at` | DateTime | Data aprovação (nullable) |
| `created_at` | DateTime | Data criação |

---

## 📜 Contracts

### `Contract`
Contratos de trabalho.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `employee` | ForeignKey | → User |
| `job_position` | ForeignKey | → JobPosition (nullable) |
| `department` | ForeignKey | → Department |
| `unit` | ForeignKey | → Unit |
| `contract_type` | Choice | [permanent, temporary, intern, contractor] |
| `status` | Choice | [draft, active, suspended, terminated] |
| `salary` | Decimal (12,2) | Salário |
| `start_date` | Date | Data início |
| `end_date` | Date | Data término (nullable) |
| `contract_document` | File | Arquivo contrato (nullable) |
| `notes` | Text | Anotações |
| `created_by` | ForeignKey | → User (nullable) |
| `approved_by` | ForeignKey | → User (nullable) |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

### `ContractOccurrence`
Ocorrências/incidentes em contratos.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `contract` | ForeignKey | → Contract |
| `occurrence_type` | Choice | [missing_document, pending_action, employee_absent, issue, note] |
| `title` | String (200) | Título |
| `description` | Text | Descrição |
| `occurrence_date` | Date | Data ocorrência |
| `registered_by` | ForeignKey | → User (nullable) |
| `is_resolved` | Boolean | Resolvida |
| `resolution_date` | Date | Data resolução (nullable) |
| `resolution_notes` | Text | Notas resolução |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

---

## 🔍 Auditing

### `AuditLog`
Trilha de auditoria de todas as ações.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `user` | ForeignKey | → User (nullable) |
| `action` | Choice | [create, update, delete, view, export, approve, reject, login, logout] |
| `entity` | String (100) | Entidade (Job, Application, etc) |
| `entity_id` | String (100) | ID da entidade |
| `entity_name` | String (300) | Nome descrição |
| `old_values` | JSON | Valores antigos (nullable) |
| `new_values` | JSON | Valores novos (nullable) |
| `ip_address` | IP | Endereço IP |
| `user_agent` | Text | User agent do browser |
| `timestamp` | DateTime | Data/hora (indexed) |

---

## 🔌 Integrations

### `N8NIntegration`
Configuração de integrações com n8n.

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `id` | UUID | Chave primária |
| `event_type` | Choice | [job_created, application_status_changed, etc] (unique) |
| `webhook_url` | URL | URL do webhook n8n |
| `is_active` | Boolean | Ativo/Inativo |
| `description` | Text | Descrição |
| `created_at` | DateTime | Data criação |
| `updated_at` | DateTime | Data atualização |

### `WebhookLog`
Log de webhooks enviados para n8n.

| Campo | Tipo | Relacionamento |
|-------|------|-----------------|
| `id` | UUID | Chave primária |
| `integration` | ForeignKey | → N8NIntegration |
| `payload` | JSON | Payload enviado |
| `status` | Choice | [pending, sent, success, failed] |
| `response_code` | PositiveInt | Código HTTP (nullable) |
| `response_body` | Text | Resposta (nullable) |
| `error_message` | Text | Mensagem erro (nullable) |
| `attempts` | PositiveInt | Número de tentativas |
| `created_at` | DateTime | Data criação |
| `sent_at` | DateTime | Data envio (nullable) |

---

## 🔗 Relacionamentos Principais

```
User (1) ──┬── (1) Profile
           ├── (N) Document
           ├── (N) InternalRequest
           ├── (1) OnboardingProcess
           ├── (1) Contract
           ├── (N) AuditLog
           └── (N) Job (created_by, approved_by)

Job (1) ───┬── (N) Application
           └── (1) ProcessStage

Candidate (1) ──── (N) Application

Application (1) ──┬── (N) Interview
                  └── (N) CandidateTest

Department (1) ───┬── (N) JobPosition
                  ├── (N) Job
                  └── (N) Contract

Unit (1) ─────────┬── (N) Job
                  └── (N) Contract

OnboardingProcess (1) ──── (N) OnboardingChecklist

OnboardingChecklist (1) ──── (N) ChecklistItem

DocumentType (1) ──── (N) Document

RequestType (1) ──── (N) InternalRequest

InternalRequest (1) ──── (N) RequestApprovalFlow

Contract (1) ──── (N) ContractOccurrence

N8NIntegration (1) ──── (N) WebhookLog
```

---

## 📌 Notas Importantes

1. **UUID**: Todos os IDs são UUID4 para melhor escalabilidade
2. **Timestamps**: Todos têm `created_at` e `updated_at`
3. **Foreign Keys**: Relacionamentos são protegidos com `on_delete` apropriado
4. **Índices**: `AuditLog` tem índices para user, entity, action e timestamp
5. **Unique Constraints**: Aplicados onde necessário (email, username, etc)

---

**Versão:** 1.0.0  
**Última atualização:** 2025-01-01
