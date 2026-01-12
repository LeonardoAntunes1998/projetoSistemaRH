# 📖 GLOSSÁRIO - Sistema de RH DSS

Definições de termos, siglas e conceitos usados no projeto.

---

## 📝 Termos Gerais

### DSS
**Decision Support System** - Sistema de Suporte à Decisão. Refere-se a sistemas que auxiliam gerentes na tomada de decisões baseadas em dados.

### RH
**Recursos Humanos** - Departamento responsável por gestão de pessoas, recrutamento, documentação, etc.

### RBAC
**Role-Based Access Control** - Controle de Acesso Baseado em Papéis/Roles. Sistema de permissões onde usuários têm roles (admin, manager, etc) que determinam acessos.

### MVP
**Minimum Viable Product** - Produto Mínimo Viável. Versão inicial com funcionalidades essenciais. O projeto está em MVP.

### API REST
**Representational State Transfer** - Arquitetura de APIs usando HTTP. Planejado para v1.1.0.

### CRUD
**Create, Read, Update, Delete** - Operações básicas em dados. Todas as views principais são CRUD.

### ORM
**Object-Relational Mapping** - Técnica que mapeia objetos Python para tabelas SQL. Django ORM é a ferramenta usada.

### Webhook
**Web Hook** - URL que recebe POST automático quando evento ocorre. N8N usa webhooks para automações.

---

## 👥 Roles (Papéis)

### Admin
Administrador do sistema. Acesso total a todos os recursos. Gerencia usuários, dados e configurações.

Permissões:
- ✅ Criar/editar/deletar tudo
- ✅ Aprovar vagas
- ✅ Validar documentos
- ✅ Ver todos audit logs
- ✅ Acessar admin Django

### RH Manager (Gestor RH)
Gerente de Recursos Humanos. Supervisiona recrutamento, onboarding, solicitações.

Permissões:
- ✅ Criar e editar vagas
- ✅ Registrar candidatos/candidaturas
- ✅ Agendar entrevistas
- ✅ Criar solicitações (férias, etc)
- ✅ Iniciar onboarding
- ✅ Aprovar documentos de equipe
- ❌ Não pode deletar
- ❌ Não pode modificar contratos

### RH Analyst (Analista RH)
Analista de Recursos Humanos. Apoia em atividades de recrutamento e administrativas.

Permissões:
- ✅ Registrar candidatos
- ✅ Registrar candidaturas
- ✅ Ver vagas e histórico
- ✅ Ver solicitações de equipe
- ❌ Não pode criar vagas
- ❌ Não pode aprovar
- ❌ Não pode validar documentos

### Contract Officer (Fiscal de Contrato)
Oficial de Contratos. Responsável por contratos e documentação de colaboradores.

Permissões:
- ✅ Ver contratos
- ✅ Registrar ocorrências
- ✅ Solicitar documentos
- ✅ Validar documentos
- ❌ Não pode modificar salário
- ❌ Não pode encerrar contrato

### Employee (Colaborador)
Funcionário/Colaborador da empresa.

Permissões:
- ✅ Ver seu próprio perfil
- ✅ Upload de documentos
- ✅ Criar solicitações (férias, etc)
- ✅ Ver seu próprio histórico
- ❌ Não pode ver dados de outros
- ❌ Não pode aprovar
- ❌ Não pode acessar recrutamento

### Candidate (Candidato)
Pessoa externa candidatando a uma vaga (não é user do sistema, apenas registro).

Permissões:
- ❌ Sem acesso ao sistema
- ℹ️ Registrado por RH Analyst/Manager

---

## 🏢 Termos Organizacionais

### Department (Departamento)
Divisão da empresa (ex: RH, TI, Financeiro, Vendas).

Campo: `name`, `description`, `manager`, `is_active`, `created_at`

Exemplos:
- Recursos Humanos
- Tecnologia da Informação
- Financeiro
- Vendas
- Marketing

### Unit (Unidade)
Localização física ou filial da empresa (ex: São Paulo, Rio de Janeiro).

Campo: `name`, `location`, `phone`, `email`, `is_active`, `created_at`

Exemplos:
- São Paulo (SP)
- Rio de Janeiro (RJ)
- Belo Horizonte (MG)

### JobPosition (Cargo)
Posição/título profissional (ex: Desenvolvedor, Designer, Gerente).

Campo: `name`, `description`, `level`, `salary_range`, `required_experience`, `is_active`

Exemplos:
- Desenvolvedor Python
- UX Designer
- Gerente de Projeto
- Analista de Dados

---

## 💼 Termos de Recrutamento

### Job (Vaga)
Posição em aberto na empresa buscando candidato.

Status:
- `draft` - Em preparação, não visível
- `open` - Vaga aberta, candidatos podem se candidatar
- `closed` - Vaga preenchida/encerrada
- `suspended` - Parada temporariamente

### Candidate (Candidato)
Pessoa externa candidatando a uma vaga. Registro no sistema (sem login).

### Application (Candidatura)
Registro do candidato se candidatando a uma vaga específica.

Status:
- `registered` - Inicial, candidato registrado
- `screening` - Triagem de CV
- `interview_scheduled` - Entrevista agendada
- `interview_completed` - Entrevista realizada
- `approved` - Candidato aprovado
- `rejected` - Candidato rejeitado
- `waiting_list` - Na lista de espera

### Interview (Entrevista)
Encontro entre candidato e recrutador para avaliar.

Tipos:
- `phone` - Entrevista por telefone
- `video` - Entrevista por videochamada
- `in_person` - Entrevista presencial
- `practical` - Teste prático/desafio técnico

Resultados:
- `pending` - Não realizada ainda
- `approved` - Candidato passou
- `rejected` - Candidato não passou

### ProcessStage (Etapa de Processo)
Etapa no funil de recrutamento (ex: Triagem, Entrevista 1, Entrevista 2, Oferta).

---

## 📋 Termos de Documentação

### Document (Documento)
Arquivo enviado por usuário (CPF, RG, diploma, etc).

Status:
- `pending` - Enviado, aguardando validação
- `submitted` - Recebido
- `validated` - Validado/aprovado
- `rejected` - Rejeitado

### DocumentType (Tipo de Documento)
Categoria de documento (CPF, RG, Diploma, Contrato, etc).

Propriedades:
- `name` - Nome do tipo
- `is_required` - Se é obrigatório
- `max_validity_days` - Validade em dias (opcional)

---

## 🎯 Termos de Solicitações

### InternalRequest (Solicitação Interna)
Solicitação de um colaborador (férias, afastamento, declaração, etc).

Tipos:
- `vacation` - Férias
- `time_off` - Afastamento/Folga
- `declaration` - Declaração (de renda, etc)
- `data_update` - Atualização de dados
- `medical_certificate` - Atestado médico

Status:
- `pending` - Aguardando aprovação
- `approved` - Aprovada
- `rejected` - Rejeitada
- `cancelled` - Cancelada pelo solicitante

Prioridades:
- `low` - Baixa
- `normal` - Normal
- `high` - Alta/Urgente

### RequestApprovalFlow (Fluxo de Aprovação)
Etapa de aprovação de uma solicitação por um aprovador.

Propriedades:
- `approver` - Usuário aprovador
- `status` - Estado dessa aprovação
- `order` - Ordem de aprovação (1º, 2º, etc)

---

## 📑 Termos de Contratos

### Contract (Contrato)
Contrato de trabalho de um colaborador.

Tipos:
- `permanent` - Contrato permanente/efetivo
- `temporary` - Contrato temporário
- `intern` - Estágio
- `contractor` - Prestador/Autônomo

Status:
- `active` - Ativo/vigente
- `inactive` - Inativo
- `terminated` - Encerrado
- `suspended` - Suspenso

### ContractOccurrence (Ocorrência de Contrato)
Incidente ou evento relacionado ao contrato.

Tipos:
- `missing_document` - Documento faltando
- `pending_action` - Ação pendente
- `employee_absent` - Colaborador ausente
- `issue` - Problema/Questão
- `note` - Anotação/Observação

---

## 👶 Termos de Onboarding

### OnboardingProcess (Processo de Onboarding)
Processo de integração de novo colaborador.

Status:
- `pending` - Aguardando início
- `in_progress` - Em andamento
- `completed` - Concluído
- `delayed` - Atrasado

### OnboardingChecklist (Checklist de Onboarding)
Grupo de tarefas a serem cumpridas no onboarding.

Exemplo:
- Documentação
- Acesso a sistemas
- Treinamento
- Apresentação

### ChecklistItem (Item de Checklist)
Tarefa individual no checklist.

Exemplo:
- Coletar documentos
- Criar conta de email
- Entregar notebook
- Fazer treinamento de segurança

---

## 🔐 Termos de Segurança & Auditoria

### AuditLog (Log de Auditoria)
Registro de ação/mudança no sistema para auditoria e compliance.

Campos:
- `user` - Quem fez a ação
- `action` - O que foi feito (create, update, delete, view, approve, etc)
- `entity` - Tipo de coisa afetada (Job, Contract, User, etc)
- `old_values` - Valores antigos (JSON)
- `new_values` - Valores novos (JSON)
- `ip_address` - IP de origem
- `user_agent` - Browser/client usado
- `timestamp` - Quando ocorreu

Ações rastreadas:
- `create` - Criação
- `update` - Atualização
- `delete` - Deleção
- `view` - Visualização
- `export` - Exportação
- `approve` - Aprovação
- `reject` - Rejeição
- `login` - Login
- `logout` - Logout

### Permission (Permissão)
Autorização para fazer algo no sistema.

Componentes:
- `code` - Identificador (ex: "job_create")
- `name` - Nome legível (ex: "Criar Vaga")
- `category` - Categoria (recruitment, contracts, etc)

### RolePermission (Permissão por Role)
Mapeamento entre Role e Permission.

---

## 🌐 Termos de Integração

### Webhook
URL que recebe POST automático quando evento ocorre.

Padrão:
```
POST {webhook_url}
Content-Type: application/json

{
  "event": "job_created",
  "timestamp": "2024-01-15T10:30:00Z",
  "data": { ... }
}
```

### N8NIntegration (Integração N8N)
Configuração de webhook para N8N automation tool.

Propriedades:
- `event_type` - Tipo de evento a disparar
- `webhook_url` - URL do webhook
- `is_active` - Se está ativa

### WebhookLog (Log de Webhook)
Registro de cada chamada de webhook.

Propriedades:
- `status` - Resultado (pending, sent, success, failed)
- `response_code` - HTTP status code
- `attempts` - Número de tentativas
- `error_message` - Se falhou, qual erro

---

## 🖥️ Termos Técnicos

### Django
Framework web Python usado para desenvolver o projeto.

### PostgreSQL
Banco de dados relacional usado para armazenar dados.

### Docker
Tecnologia de containerização para empacotar e rodar a aplicação.

### Gunicorn
Servidor WSGI que roda a aplicação Django.

### Nginx
Reverse proxy e servidor web que fica na frente do Gunicorn.

### UUID
Identificador único universal (ex: 550e8400-e29b-41d4-a716-446655440000).

Vantagens:
- Único globalmente
- Não sequencial (mais seguro)
- Distribuído

### Token
Chave temporária para autenticação em APIs.

### Middleware
Componente que processa todas as requisições/respostas.

### Serializer
Componente que converte dados Python ↔ JSON (futuro DRF).

---

## 📊 Termos de Dados

### Model
Classe Python que representa uma tabela no banco de dados.

### Migration
Script que cria/altera estrutura do banco de dados.

### Fixture
Dados de exemplo para teste.

### Query
Busca de dados no banco (ex: `User.objects.filter(role='admin')`).

### Index
Estrutura que acelera buscas em um campo específico.

---

## 🔄 Termos de Workflow

### Status Workflow
Fluxo de estados que um recurso passa (ex: draft → open → closed).

### Approval Workflow
Fluxo de aprovações (ex: solicitação → gerente aprova → RH aprova → fim).

### State Machine
Máquina de estados que governa transições válidas entre estados.

---

## 📱 Termos de Frontend

### Template
Arquivo HTML que define a aparência das páginas.

### Context
Dados passados do view para o template.

### Bootstrap
Framework CSS para design responsivo.

### CSRF Token
Token de segurança para prevenir ataques CSRF em forms.

---

## 🎓 Termos Acadêmicos/Padrões

### DRY
**Don't Repeat Yourself** - Não repita código. Extraia para funções/classes.

### KISS
**Keep It Simple, Stupid** - Mantenha simples. Não over-engineer.

### YAGNI
**You Ain't Gonna Need It** - Não implemente features que não precisa agora.

### MVC
**Model-View-Controller** - Arquitetura separando dados (Model), lógica (Controller), apresentação (View). Django segue MTV: Model-Template-View.

### SOA
**Service-Oriented Architecture** - Aplicação como conjunto de serviços independentes.

### REST
**Representational State Transfer** - Estilo arquitetural para APIs web.

---

## 📏 Termos de Processo

### Sprint
Iteração de desenvolvimento (ex: 2 semanas).

### User Story
Descrição de feature do ponto de vista do usuário (ex: "Como colaborador, quero fazer upload de documento").

### Acceptance Criteria
Critérios de aceitação para uma user story.

### Backlog
Lista de features a implementar.

### Technical Debt
Código que precisa ser refatorado/melhorado.

---

## 🌍 Termos de Localização

### Locale
Configuração regional (idioma, timezone, formato de data).

### i18n
**Internationalization** - Tornar app em múltiplos idiomas.

### l10n
**Localization** - Adaptar para local específico.

---

## 📞 Contatos Úteis

### Para Dúvidas Sobre...

| Tópico | Veja |
|--------|------|
| RBAC | [RBAC.md](RBAC.md) |
| Models | [MODELS.md](MODELS.md) |
| Setup | [QUICKSTART.md](QUICKSTART.md) |
| Produção | [DEPLOYMENT.md](DEPLOYMENT.md) |
| Desenvolvimento | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Estrutura | [INDEX.md](INDEX.md) |
| APIs | [API_REFERENCE.md](API_REFERENCE.md) |
| Histórico | [CHANGELOG.md](CHANGELOG.md) |

---

**Última atualização**: Janeiro de 2024

**Versão**: 1.0

*Glossário em constante atualização. Sugestões? Abra uma issue!*
