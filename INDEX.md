# 📚 Índice de Documentação - Sistema de RH DSS

Navegação rápida para toda documentação do projeto.

---

## 🚀 Comece Aqui

### Para Todos
1. **[START_HERE.md](START_HERE.md)** ← COMECE AQUI! 👈
   - Escolha seu caminho
   - Tempos de leitura
   - Checklists por perfil
   - Próximos passos

### Para Usuários Finais
2. **[QUICKSTART.md](QUICKSTART.md)** - Inicie em 5 minutos
   - Setup com Docker
   - Setup com Python local
   - Credenciais padrão
   - Comandos frequentes

### Para Desenvolvedores
3. **[health_check.py](health_check.py)** - Valide o setup
   ```bash
   python health_check.py
   ```

4. **[CONTRIBUTING.md](CONTRIBUTING.md)** - Guia de contribuição
   - Estrutura do projeto
   - Padrões de código
   - Como adicionar recursos
   - Process de pull request

---

## 📖 Documentação Completa

### Instalação & Setup

| Documento | Para Quem | Tempo |
|-----------|-----------|-------|
| [README.md](README.md) | Todos | 15 min |
| [QUICKSTART.md](QUICKSTART.md) | Novos usuários | 5 min |
| [DEPLOYMENT.md](DEPLOYMENT.md) | DevOps/Produção | 30 min |

### Desenvolvimento

| Documento | Tópico | Tempo |
|-----------|--------|-------|
| [CONTRIBUTING.md](CONTRIBUTING.md) | Como contribuir | 20 min |
| [MODELS.md](MODELS.md) | Estrutura de dados | 25 min |
| [API_REFERENCE.md](API_REFERENCE.md) | Endpoints (futuro) | 20 min |
| [RBAC.md](RBAC.md) | Controle de acesso | 15 min |

---

## 🗂️ Documentação por Seção

### 1. Começando 

```
QUICKSTART.md         → 5 minutos para rodar
├─ Docker setup
├─ Python local setup
├─ Credenciais padrão
└─ Erros comuns
```

### 2. Entendendo o Projeto

```
README.md             → Visão geral (15 min)
├─ Arquitetura
├─ Tecnologias
├─ Funcionalidades
├─ Como rodar
├─ Rotas principais
├─ RBAC explicado
├─ N8N webhooks
└─ Troubleshooting

MODELS.md             → Estrutura de dados (25 min)
├─ Cada app (9 apps)
├─ Todos os modelos (30+)
├─ Campos e tipos
├─ Relacionamentos
└─ Índices

RBAC.md               → Segurança (15 min)
├─ 6 Roles explicados
├─ Matriz de permissões
├─ Como verificar permissões
├─ Exemplos em código
├─ Como estender
└─ Checklist de segurança
```

### 3. Desenvolvendo Localmente

```
health_check.py       → Validar setup (2 min)
├─ Verificar estrutura
├─ Verificar arquivos
├─ Verificar apps
├─ Verificar templates
├─ Verificar Python
└─ Verificar Django

CONTRIBUTING.md       → Expandir o sistema (30 min)
├─ Estrutura projeto
├─ Padrões de código
│  ├─ Models
│  ├─ Views
│  ├─ Templates
│  └─ URLs
├─ Adicionar novo recurso (passo a passo)
├─ Testes (futuro)
├─ Debug
└─ Checklist de PR
```

### 4. Integrações & APIs

```
API_REFERENCE.md      → Endpoints (20 min)
├─ Visão geral
├─ Autenticação
├─ Recursos por app
│  ├─ Accounts
│  ├─ Recruitment
│  ├─ Documents
│  ├─ Requests
│  ├─ Contracts
│  ├─ Onboarding
│  └─ Integrations
├─ Webhooks N8N
├─ Exemplos de código
└─ Tratamento de erros
```

### 5. Colocando em Produção

```
DEPLOYMENT.md         → Deploy (30 min)
├─ Checklist segurança
├─ Checklist performance
├─ Setup no servidor
├─ Docker em produção
├─ HTTPS + Let's Encrypt
├─ Backup & Recovery
├─ Monitoramento
├─ Manutenção
└─ Troubleshooting
```

---

## 🎯 Guias Rápidos

### Usando o Sistema

**Sou um novo usuário. Como eu...**

- **Faço login?** → [QUICKSTART](QUICKSTART.md#-credenciais-padrão)
- **Crio uma vaga?** → [README - Vagas](README.md#-funcionalidades-principais)
- **Busco candidatos?** → [README - Recrutamento](README.md#-funcionalidades-principais)
- **Faço uma solicitação?** → [README - Solicitações](README.md#-funcionalidades-principais)
- **Upload de documento?** → [README - Documentos](README.md#-funcionalidades-principais)

### Desenvolvendo

**Sou desenvolvedor. Como eu...**

- **Configuro o ambiente?** → [CONTRIBUTING](CONTRIBUTING.md#-setup-local)
- **Crio um novo model?** → [CONTRIBUTING](CONTRIBUTING.md#-padrões-de-código)
- **Crio uma nova view?** → [CONTRIBUTING](CONTRIBUTING.md#views)
- **Crio novo recurso (app)?** → [CONTRIBUTING](CONTRIBUTING.md#-adicionar-novo-recurso-passo-a-passo)
- **Entendo a estrutura?** → [CONTRIBUTING](CONTRIBUTING.md#-estrutura-de-projeto)
- **Debugo um erro?** → [CONTRIBUTING](CONTRIBUTING.md#-debug)

### Deployando

**Sou DevOps. Como eu...**

- **Coloco em produção?** → [DEPLOYMENT](DEPLOYMENT.md#-deployment-com-docker)
- **Configuro HTTPS?** → [DEPLOYMENT](DEPLOYMENT.md#-configuração-https-com-lets-encrypt)
- **Faço backup?** → [DEPLOYMENT](DEPLOYMENT.md#-backup-e-recovery)
- **Monitoro o sistema?** → [DEPLOYMENT](DEPLOYMENT.md#-monitoramento)
- **Soluciono problemas?** → [DEPLOYMENT](DEPLOYMENT.md#-troubleshooting-produção)

### Segurança

**Como funciona permissões?** → [RBAC.md](RBAC.md)

**Como adicionar nova role?** → [RBAC.md - Extension](RBAC.md#extensão-adicionar-novo-role)

---

## 📊 Mapas Visuais

### Fluxo de Login

```
Usuário → /accounts/login/ → Valida credenciais → Dashboard
                                       ↓
                              Verifica role/permissões
                                       ↓
                             Carrega menu específico do role
```

### Fluxo de Recrutamento (Vagas → Contratação)

```
RH Manager                                  Candidato
    ↓                                          ↓
    + Nova Vaga                            + Candidatura
    ↓                                          ↓
Admin Aprova Vaga          ←→               Vaga Aberta
    ↓                                          ↓
RH Analyst Registra                      Agendamento
Candidato                                Entrevista
    ↓                                          ↓
  Entrevista                           Resultado Enviado
    ↓                                          ↓
Aprovar / Rejeitar          ←→          Email de Resposta
    ↓                                          ↓
Se Aprovado: Gerar                     Se Aprovado:
Contrato                               Onboarding
```

### Fluxo de Permissões

```
Usuário with role X
    ↓
view @login_required
    ↓
if request.user.role in ALLOWED_ROLES
    ↓
if yes: Continue → Render template
    ↓
if no: Return 403 Forbidden
```

---

## 🔍 Busca por Tópico

### Autenticação & Usuários
- [RBAC.md](RBAC.md) - Sistema de permissões
- [README.md - RBAC](README.md#-controle-de-acesso-rbac) - Explicação simples
- [MODELS.md - Accounts](MODELS.md#-accounts) - Estrutura de dados
- [CONTRIBUTING.md - Padrões de Views](CONTRIBUTING.md#views) - Como proteger views

### Recrutamento
- [README.md - Funcionalidades](README.md#-funcionalidades-principais)
- [MODELS.md - Recruitment](MODELS.md#-recruitment) - Estrutura (jobs, candidates, applications)
- [CONTRIBUTING.md - Adicionar novo app](CONTRIBUTING.md#-adicionar-novo-recurso-passo-a-passo) - Exemplo com "Benefícios"

### Documentos
- [MODELS.md - Documents](MODELS.md#-documents) - Estrutura
- [README.md - Upload de Arquivos](README.md#-upload-de-arquivos-com-armazenamento-local) - Como funciona

### Solicitações Internas
- [MODELS.md - Requests](MODELS.md#-requests) - Estrutura
- [README.md - Workflow de Aprovação](README.md#-funcionalidades-principais)

### Contratos
- [MODELS.md - Contracts](MODELS.md#-contracts)
- [README.md - Gestão de Contratos](README.md#-funcionalidades-principais)

### Onboarding
- [MODELS.md - Onboarding](MODELS.md#-onboarding)
- [README.md - Integração de Novos Hires](README.md#-funcionalidades-principais)

### Integrações & Webhooks
- [README.md - N8N Webhooks](README.md#-webhook-automation-com-n8n)
- [API_REFERENCE.md - Webhooks](API_REFERENCE.md#-webhooks)
- [MODELS.md - Integrations](MODELS.md#-integrations)

### Auditoria
- [MODELS.md - Auditing](MODELS.md#-auditing)
- [README.md - Logging](README.md#-funcionalidades-principais)

### Docker & DevOps
- [QUICKSTART.md - Docker](QUICKSTART.md#-opção-1-docker-recomendado)
- [DEPLOYMENT.md - Setup servidor](DEPLOYMENT.md#-preparar-servidor)
- [README.md - Docker](README.md#-instalação-com-docker) - Visão geral

### Produção
- [DEPLOYMENT.md](DEPLOYMENT.md) - Tudo sobre deploy
- [RBAC.md - Security Checklist](RBAC.md#checklist-de-segurança) - Segurança

### Troubleshooting
- [QUICKSTART.md - Erros Comuns](QUICKSTART.md#-erros-comuns)
- [README.md - Troubleshooting](README.md#-troubleshooting)
- [DEPLOYMENT.md - Troubleshooting Produção](DEPLOYMENT.md#-troubleshooting-produção)
- [CONTRIBUTING.md - Debug](CONTRIBUTING.md#-debug)

---

## 📱 Acesso Rápido (Mobile/Pequenas Telas)

```
🚀 QUICKSTART         → Começar em 5 min
📚 README             → Visão geral
🔐 RBAC               → Segurança
🗂️ MODELS              → Dados
💻 CONTRIBUTING       → Desenvolver
🚢 DEPLOYMENT         → Produção
📡 API_REFERENCE      → Integrações
🏥 health_check.py    → Validar
```

---

## 📅 Roadmap de Leitura

### Primeira Semana (Novo Dev)

**Dia 1:**
- [ ] QUICKSTART.md - Rodar localmente
- [ ] health_check.py - Validar setup
- [ ] README.md - Entender projeto

**Dia 2:**
- [ ] MODELS.md - Entender estrutura
- [ ] RBAC.md - Entender segurança

**Dias 3-5:**
- [ ] CONTRIBUTING.md - Estudar padrões
- [ ] CONTRIBUTING.md - Fazer primeiro PR

### Primeira Semana (DevOps)

**Dia 1:**
- [ ] QUICKSTART.md - Docker
- [ ] README.md - Visão geral

**Dias 2-3:**
- [ ] DEPLOYMENT.md - Inteiro
- [ ] DEPLOYMENT.md - Pratica em servidor teste

**Dias 4-5:**
- [ ] Backup & Recovery
- [ ] Monitoramento
- [ ] HTTPS setup

---

## ❓ FAQ Documentação

**Onde começo?**
→ [QUICKSTART.md](QUICKSTART.md) se quer rodar, ou [README.md](README.md) para entender

**Como faço um recurso novo?**
→ [CONTRIBUTING.md - Adicionar novo recurso](CONTRIBUTING.md#-adicionar-novo-recurso-passo-a-passo)

**Como protejo uma view?**
→ [RBAC.md](RBAC.md) ou [CONTRIBUTING.md - Views](CONTRIBUTING.md#views)

**Como coloco em produção?**
→ [DEPLOYMENT.md](DEPLOYMENT.md)

**Onde estão os modelos de dados?**
→ [MODELS.md](MODELS.md)

**Como integro com N8N?**
→ [README.md - Webhooks](README.md#-webhook-automation-com-n8n) ou [API_REFERENCE.md - Webhooks](API_REFERENCE.md#-webhooks)

**Como erro de Docker?**
→ [QUICKSTART.md - Erros Comuns](QUICKSTART.md#-erros-comuns)

---

## 🔗 Links Externos

- **Django Docs**: https://docs.djangoproject.com/
- **Docker**: https://docs.docker.com/
- **PostgreSQL**: https://www.postgresql.org/docs/
- **Bootstrap 5**: https://getbootstrap.com/docs/5.0/
- **N8N**: https://docs.n8n.io/

---

## 📞 Precisa de Ajuda?

1. **Procure no Índice** - Ache a documentação relevante aqui
2. **Leia a doc relevante** - Ache a resposta na doc indicada
3. **Search keywords** - Use Ctrl+F para buscar nas docs
4. **Check CONTRIBUTING** - Para padrões de código
5. **Check README** - Para troubleshooting geral
6. **Check DEPLOYMENT** - Para problemas de produção

---

## 🎓 Documentação por Nível

### Iniciante (Novo Usuário/Dev)
1. [QUICKSTART.md](QUICKSTART.md)
2. [README.md](README.md) - Seções gerais
3. [RBAC.md](RBAC.md) - Básico

### Intermediário (Dev Ativo)
1. [MODELS.md](MODELS.md)
2. [CONTRIBUTING.md](CONTRIBUTING.md)
3. [API_REFERENCE.md](API_REFERENCE.md) - Futuro

### Avançado (Arquiteto/DevOps)
1. [DEPLOYMENT.md](DEPLOYMENT.md)
2. [CONTRIBUTING.md - Extensão](CONTRIBUTING.md#-adicionar-novo-recurso-passo-a-passo)
3. [RBAC.md - Extensão](RBAC.md#extensão-adicionar-novo-role)

---

**Última atualização**: Janeiro de 2024

**Versão**: 1.0 MVP

**Status**: ✅ Documentação Completa

---

*Dúvidas? Procure na documentação. Não encontrou? Abra uma issue! 🚀*
