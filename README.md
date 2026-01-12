# 🏢 Sistema de RH - DSS

Um sistema de gestão de recursos humanos centralizado, modular e escalável, construído com **Django** + **PostgreSQL** + **Docker**.

## 📋 Visão Geral

O **Sistema de RH - DSS** foi desenvolvido para reduzir custos operacionais e retrabalho, consolidando processos de RH em uma única plataforma:

- ✅ Gestão de vagas e recrutamento
- ✅ Banco de talentos com tags e prioridades
- ✅ Onboarding com checklists
- ✅ Gerenciamento de documentos
- ✅ Solicitações internas (férias, afastamento, etc)
- ✅ Contratos e ocorrências
- ✅ Auditoria completa
- ✅ Integrações n8n via webhooks
- ✅ RBAC (controle de acesso por perfil)

---

## 🎯 Perfis (RBAC)

| Perfil | Acesso |
|--------|--------|
| **Administrador** | CRUD completo, integrações, auditoria, parâmetros |
| **RH Gestor** | Aprovar/reprovar vagas, candidaturas, solicitações, relatórios |
| **RH Analista** | Registrar candidaturas, triagem, onboarding, documentos |
| **Fiscal de Contrato** | Consultar colaboradores, registrar ocorrências |
| **Colaborador** | Dados pessoais, documentos, solicitações internas |
| **Candidato** | Cadastro, candidatura, acompanhamento |

---

## 🗂️ Arquitetura

### Estrutura do Projeto

```
projetoSistemaRH/
├── app/
│   ├── core/                 # Dashboard principal
│   ├── accounts/             # Autenticação e usuários (RBAC)
│   ├── org/                  # Parâmetros organizacionais
│   ├── recruitment/          # Recrutamento e candidaturas
│   ├── onboarding/           # Onboarding de novos colaboradores
│   ├── documents/            # Gestão de documentos
│   ├── requests/             # Solicitações internas
│   ├── contracts/            # Gestão de contratos
│   ├── auditing/             # Trilha de auditoria
│   └── integrations/         # Integrações (n8n, webhooks)
├── config/                   # Configuração Django
├── templates/                # Templates HTML
├── static/                   # CSS, JS
├── media/                    # Uploads
├── docker-compose.yml        # Orquestração Docker
├── Dockerfile                # Imagem da aplicação
├── requirements.txt          # Dependências Python
├── nginx.conf                # Configuração reverse proxy
├── .env.example              # Variáveis de ambiente
└── README.md                 # Este arquivo
```

### Arquitetura de Banco de Dados

**Principais Models:**

- **User** (custom): Usuários com role (admin, rh_manager, etc)
- **Profile**: Dados pessoais expandidos
- **Job**: Vagas abertas
- **Candidate**: Candidatos (pessoas externas)
- **Application**: Candidaturas (relação Candidate ↔ Job)
- **Interview**: Entrevistas agendadas
- **OnboardingProcess**: Processo de onboarding
- **OnboardingChecklist**: Checklists com items
- **Document**: Documentos (CPF, RG, etc)
- **InternalRequest**: Solicitações (férias, afastamento)
- **Contract**: Contratos de trabalho
- **ContractOccurrence**: Ocorrências em contratos
- **AuditLog**: Trilha de auditoria
- **N8NIntegration**: Configurações de webhook
- **Department, Unit, JobPosition, DocumentType, ProcessStage, RequestType**: Parâmetros

---

## 🚀 Como Rodar com Docker

### Pré-requisitos

- **Docker** 20.10+
- **Docker Compose** 2.0+
- ~2GB de RAM livre

### 1️⃣ Clonar / Preparar o Projeto

```bash
# Clonar ou descompactar o projeto
cd projetoSistemaRH

# Criar arquivo .env com as configurações
cp .env.example .env

# (Opcional) Ajustar variáveis no .env
```

### 2️⃣ Iniciar os Containers

```bash
# Build e start (primeira vez)
docker-compose up --build

# Ou apenas start (próximas vezes)
docker-compose up

# Em background (daemon)
docker-compose up -d
```

### 3️⃣ Verificar Logs

```bash
# Logs do Django
docker-compose logs -f web

# Logs do PostgreSQL
docker-compose logs -f postgres

# Todos os logs
docker-compose logs -f
```

### 4️⃣ Acessar a Aplicação

- **URL Principal**: http://localhost
- **Django Admin**: http://localhost/admin
- **Banco de Dados**: localhost:5432

### 5️⃣ Logins de Teste

Após a inicialização, use estas credenciais:

| Usuário | Senha | Perfil |
|---------|-------|--------|
| admin | admin123 | Administrador |
| manager | manager123 | RH Gestor |
| analyst | analyst123 | RH Analista |
| officer | officer123 | Fiscal Contrato |
| employee | employee123 | Colaborador |

---

## 🛠️ Comandos Úteis

### Docker

```bash
# Parar containers
docker-compose down

# Remover volumes (limpar BD)
docker-compose down -v

# Rebuild após mudanças no código
docker-compose up --build

# Ver containers rodando
docker-compose ps

# Executar comando no container
docker-compose exec web python manage.py <comando>
```

### Django (dentro do container)

```bash
# Criar migrações
docker-compose exec web python manage.py makemigrations

# Aplicar migrações
docker-compose exec web python manage.py migrate

# Seed de dados iniciais
docker-compose exec web python manage.py seed_initial_data

# Criar superuser
docker-compose exec web python manage.py createsuperuser

# Shell interativo
docker-compose exec web python manage.py shell

# Coletar arquivos estáticos
docker-compose exec web python manage.py collectstatic
```

---

## 📊 Rotas Principais

### Autenticação
- `GET  /accounts/login/` → Login
- `GET  /accounts/logout/` → Logout
- `GET  /accounts/profile/` → Meu perfil
- `POST /accounts/profile/edit/` → Editar perfil

### Dashboard
- `GET /` → Dashboard principal

### Recrutamento
- `GET  /recruitment/jobs/` → Listar vagas
- `POST /recruitment/jobs/create/` → Criar vaga
- `GET  /recruitment/jobs/<id>/` → Detalhe da vaga
- `GET  /recruitment/candidates/` → Listar candidatos
- `GET  /recruitment/candidates/<id>/` → Detalhe do candidato
- `GET  /recruitment/applications/<id>/` → Detalhe candidatura
- `POST /recruitment/applications/<id>/status/` → Mudar status

### Onboarding
- `GET /onboarding/` → Listar onboardings
- `GET /onboarding/<id>/` → Detalhe do onboarding
- `POST /onboarding/checklist-item/<id>/toggle/` → Marcar checklist

### Documentos
- `GET  /documents/` → Listar documentos
- `POST /documents/upload/` → Upload documento
- `GET  /documents/<id>/` → Detalhe documento

### Solicitações
- `GET  /requests/` → Listar solicitações
- `POST /requests/create/` → Criar solicitação
- `GET  /requests/<id>/` → Detalhe solicitação
- `POST /requests/<id>/approve/` → Aprovar
- `POST /requests/<id>/reject/` → Rejeitar

### Contratos
- `GET  /contracts/` → Listar contratos
- `GET  /contracts/<id>/` → Detalhe contrato
- `POST /contracts/<id>/occurrence/register/` → Registrar ocorrência

### Administração
- `GET /org/` → Dashboard organizacional
- `GET /auditing/logs/` → Logs de auditoria
- `GET /integrations/` → Integrações n8n
- `GET /admin/` → Admin Django padrão

---

## 🔐 Estratégia de Controle de Acesso (RBAC)

Cada view verifica o `role` do usuário:

```python
def job_list(request):
    if not request.user.role in ['admin', 'rh_manager', 'rh_analyst']:
        return HttpResponseForbidden("Acesso negado")
    # ... resto da view
```

**Modelo de Permissões:**
- `accounts.Permission` → Define ações (create_job, edit_job, etc)
- `accounts.RolePermission` → Mapeia role → permission
- Verificação em middleware e views

---

## 🔌 Integrações n8n

### Webhooks Disponíveis

A aplicação dispara webhooks para n8n em eventos como:

- `job_created` → Vaga criada
- `application_status_changed` → Status de candidatura alterado
- `onboarding_started` → Onboarding iniciado
- `onboarding_pending` → Pendência de onboarding
- `request_created` → Solicitação criada
- `request_status_changed` → Status de solicitação alterado

### Como Configurar

1. Ir em `/integrations/` (Admin)
2. Ativar integração desejada
3. Adicionar URL do webhook n8n
4. Salvar

**Payload Example:**
```json
{
  "event": "job_created",
  "id": "uuid-da-vaga",
  "title": "Desenvolvedor Python",
  "department": "TI",
  "timestamp": "2025-01-01T10:30:00Z"
}
```

---

## 📝 Exemplos de Uso

### 1. Criar uma Vaga

```
1. Login como RH Gestor
2. Menu → Vagas → + Nova Vaga
3. Preencher:
   - Título: "Desenvolvedor Python"
   - Cargo: Selecionar
   - Departamento: TI
   - Unidade: São Paulo
   - Descrição / Requisitos
4. Salvar → Status: "Rascunho"
5. Apresentar para aprovação do RH Gestor
```

### 2. Registrar Candidatura

```
1. Login como Candidato
2. Buscar vaga (externa ou via email)
3. Preencher dados + upload currículo
4. Enviar
5. RH Analista triará e atualizará status
```

### 3. Onboarding

```
1. Login como RH Analista
2. Ir em Onboarding
3. Selecionar colaborador
4. Criar checklists (IT, Documentos, etc)
5. Marcar itens conforme concluído
6. Sistema notifica via webhook n8n
```

### 4. Solicitação de Férias

```
1. Login como Colaborador
2. Solicitações → Nova
3. Tipo: Férias
4. Data início / fim
5. Enviar
6. Gestor/Analista aprova/rejeita
```

---

## 🐛 Troubleshooting

### Container não inicia

```bash
# Ver logs
docker-compose logs web

# Verificar se porta 8000 está livre
lsof -i :8000

# Remover container antigo
docker-compose down && docker-compose up --build
```

### Erro de conexão com BD

```bash
# Verificar se postgres está rodando
docker-compose ps

# Resetar DB (CUIDADO!)
docker-compose down -v && docker-compose up --build
```

### Migrações pendentes

```bash
docker-compose exec web python manage.py migrate
```

### Permissão negada em upload

```bash
# Ajustar permissões da pasta media
docker-compose exec web chmod -R 755 /app/media
```

---

## 📦 Dependências

- **Django 4.2.8** → Framework web
- **PostgreSQL 15** → Banco de dados
- **psycopg2** → Adapter PostgreSQL
- **Pillow** → Processamento de imagens
- **requests** → HTTP client
- **Gunicorn** → WSGI server
- **Nginx** → Reverse proxy

---

## 🎓 Próximos Passos (MVP+)

- [ ] Autenticação LDAP/SSO
- [ ] Relatórios avançados (BI)
- [ ] Calendário visual
- [ ] SMS/Email notifications
- [ ] API REST (DRF)
- [ ] Mobile app
- [ ] Testes automatizados
- [ ] CI/CD (GitHub Actions)
- [ ] Backup automático

---

## 📞 Suporte

Para dúvidas ou melhorias:

1. Verificar logs: `docker-compose logs -f`
2. Testar em ambiente de dev
3. Consultar documentação Django: https://docs.djangoproject.com
4. Abrir issue no repositório

---

## 📄 Licença

Proprietário (DSS). Todos os direitos reservados.

---

## 👥 Contribuidores

- Arquiteto/Desenvolvedor Sênior (Django)

---

**Versão:** 1.0.0 (MVP)  
**Última atualização:** 2025-01-01  
**Status:** ✅ Pronto para uso
