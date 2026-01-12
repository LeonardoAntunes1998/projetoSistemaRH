# 📡 API REFERENCE - Sistema de RH DSS

Referência de endpoints e padrões para integração com o Sistema de RH.

---

## 🎯 Visão Geral

**Base URL**: `http://localhost/api/` (futuro)

**Status**: MVP com views baseadas em templates. API REST será implementada em v2.0.

**Autenticação**: Django Session Auth (implementado) + Token Auth (a fazer)

---

## 🔐 Autenticação

### 1. Session-Based (Atual - Desenvolvimento)

```bash
# Login
POST /accounts/login/
Content-Type: application/x-www-form-urlencoded

username=admin&password=admin123

# Response: Set-Cookie: sessionid=...
```

### 2. Token-Based (Futuro - REST API)

```bash
# Obter token
POST /api/v1/auth/token/
Content-Type: application/json

{
  "username": "admin",
  "password": "admin123"
}

# Response
{
  "token": "abc123..."
}

# Usar em requests
Authorization: Token abc123...
```

---

## 👥 Accounts (Contas de Usuários)

### Listar Usuários

**Em Desenvolvimento (sem API ainda)**

```
GET /api/v1/users/
```

```json
[
  {
    "id": "uuid",
    "username": "admin",
    "email": "admin@example.com",
    "role": "admin",
    "is_active": true,
    "created_at": "2024-01-15T10:30:00Z"
  }
]
```

### Obter Perfil do Usuário

```
GET /api/v1/users/profile/
```

```json
{
  "id": "uuid",
  "username": "admin",
  "email": "admin@example.com",
  "first_name": "Admin",
  "last_name": "User",
  "role": "admin",
  "phone": "11999999999",
  "profile": {
    "department": "TI",
    "birth_date": "1990-01-01",
    "address": "Rua X, 123"
  }
}
```

### Atualizar Perfil

```
PUT /api/v1/users/profile/
Content-Type: application/json

{
  "first_name": "João",
  "last_name": "Silva",
  "phone": "11999999999",
  "birth_date": "1990-01-01"
}
```

---

## 🏢 Org (Organização)

### Listar Departamentos

```
GET /api/v1/departments/
```

```json
[
  {
    "id": "uuid",
    "name": "Recursos Humanos",
    "description": "Gestão de RH",
    "manager": "admin",
    "is_active": true,
    "created_at": "2024-01-15T10:30:00Z"
  }
]
```

### Obter Departamento

```
GET /api/v1/departments/{id}/
```

### Criar Departamento

```
POST /api/v1/departments/
Content-Type: application/json
Authorization: Token admin_token

{
  "name": "Financeiro",
  "description": "Departamento Financeiro",
  "manager": "user_uuid"
}
```

**Response**: 201 Created + departamento criado

### Listar Unidades

```
GET /api/v1/units/
```

### Listar Cargos

```
GET /api/v1/positions/
```

---

## 💼 Recruitment (Recrutamento)

### Listar Vagas

```
GET /api/v1/jobs/
GET /api/v1/jobs/?status=open
GET /api/v1/jobs/?department=uuid
```

```json
[
  {
    "id": "uuid",
    "title": "Desenvolvedor Python",
    "department": "TI",
    "position": "Desenvolvedor",
    "status": "open",
    "description": "Buscamos dev Python...",
    "requirements": "5 anos experiência...",
    "salary_min": 5000.00,
    "salary_max": 8000.00,
    "vacancy_count": 2,
    "applications_count": 5,
    "created_at": "2024-01-15T10:30:00Z",
    "created_by": "manager"
  }
]
```

### Criar Vaga

```
POST /api/v1/jobs/
Content-Type: application/json
Authorization: Token manager_token

{
  "title": "UX Designer",
  "position": "uuid_position",
  "department": "uuid_department",
  "unit": "uuid_unit",
  "description": "Procuramos UX Designer...",
  "requirements": "Experiência com Figma...",
  "salary_min": 4000,
  "salary_max": 6000,
  "vacancy_count": 1
}
```

### Listar Candidatos

```
GET /api/v1/candidates/
GET /api/v1/candidates/?search=João
```

```json
[
  {
    "id": "uuid",
    "name": "João Silva",
    "email": "joao@example.com",
    "phone": "11987654321",
    "curriculum_url": "/media/curriculos/joao.pdf",
    "priority": "high",
    "tags": ["python", "django"],
    "created_at": "2024-01-15T10:30:00Z"
  }
]
```

### Registrar Candidatura

```
POST /api/v1/applications/
Content-Type: application/json

{
  "job": "uuid_job",
  "candidate": "uuid_candidate",
  "notes": "Candidato indicado por...",
  "stage": "uuid_stage"
}
```

**Response**: 201 Created + candidatura criada

### Listar Entrevistas

```
GET /api/v1/interviews/
GET /api/v1/interviews/?job=uuid
GET /api/v1/interviews/?type=phone
```

```json
[
  {
    "id": "uuid",
    "job": "uuid",
    "candidate": "João Silva",
    "type": "phone",
    "scheduled_at": "2024-02-15T14:00:00Z",
    "score": 8.5,
    "result": "approved",
    "interviewer": "manager",
    "notes": "Ótimo candidato..."
  }
]
```

### Registrar Entrevista

```
POST /api/v1/interviews/
Content-Type: application/json
Authorization: Token manager_token

{
  "application": "uuid",
  "type": "in_person",
  "scheduled_at": "2024-02-15T14:00:00Z",
  "score": 8.5,
  "result": "approved",
  "notes": "Candidato aprovado"
}
```

---

## 📋 Documents (Documentos)

### Listar Documentos do Usuário

```
GET /api/v1/documents/
GET /api/v1/documents/?type=contract
GET /api/v1/documents/?status=validated
```

```json
[
  {
    "id": "uuid",
    "user": "uuid",
    "document_type": "CPF",
    "file_url": "/media/documents/cpf.pdf",
    "status": "validated",
    "expiration_date": "2025-12-31",
    "validated_by": "admin",
    "validated_at": "2024-01-20T10:00:00Z"
  }
]
```

### Upload Documento

```
POST /api/v1/documents/
Content-Type: multipart/form-data

file: <arquivo>
document_type: uuid_document_type
```

### Validar Documento

```
PATCH /api/v1/documents/{id}/validate/
Content-Type: application/json
Authorization: Token admin_token

{
  "status": "validated",
  "notes": "Documento OK"
}
```

---

## 📝 Requests (Solicitações Internas)

### Listar Solicitações

```
GET /api/v1/requests/
GET /api/v1/requests/?type=vacation
GET /api/v1/requests/?status=pending
GET /api/v1/requests/?assigned_to=uuid
```

```json
[
  {
    "id": "uuid",
    "request_type": "Férias",
    "title": "Férias - Jan 2024",
    "description": "Gostaria de tirar férias...",
    "requester": "employee",
    "status": "pending",
    "priority": "normal",
    "start_date": "2024-02-01",
    "end_date": "2024-02-15",
    "approvals": [
      {
        "approver": "manager",
        "status": "pending",
        "approved_at": null
      }
    ],
    "created_at": "2024-01-15T10:30:00Z"
  }
]
```

### Criar Solicitação

```
POST /api/v1/requests/
Content-Type: application/json

{
  "request_type": "uuid",
  "title": "Férias - Fevereiro",
  "description": "Solicito férias de 01 a 15 de fevereiro",
  "start_date": "2024-02-01",
  "end_date": "2024-02-15",
  "priority": "normal"
}
```

### Aprovar Solicitação

```
POST /api/v1/requests/{id}/approve/
Content-Type: application/json
Authorization: Token manager_token

{
  "notes": "Aprovado!"
}
```

### Rejeitar Solicitação

```
POST /api/v1/requests/{id}/reject/
Content-Type: application/json
Authorization: Token manager_token

{
  "notes": "Orçamento insuficiente"
}
```

---

## 📑 Contracts (Contratos)

### Listar Contratos

```
GET /api/v1/contracts/
GET /api/v1/contracts/?employee=uuid
GET /api/v1/contracts/?status=active
```

```json
[
  {
    "id": "uuid",
    "employee": "João Silva",
    "position": "Desenvolvedor",
    "department": "TI",
    "type": "permanent",
    "status": "active",
    "salary": 7000.00,
    "start_date": "2020-01-15",
    "end_date": null,
    "contract_url": "/media/contracts/contract_123.pdf"
  }
]
```

### Registrar Ocorrência

```
POST /api/v1/contracts/{id}/occurrences/
Content-Type: application/json
Authorization: Token officer_token

{
  "occurrence_type": "missing_document",
  "description": "Documento de saúde ocupacional faltando",
  "resolution": null
}
```

---

## 👥 Onboarding (Integração)

### Listar Processos de Onboarding

```
GET /api/v1/onboarding/
GET /api/v1/onboarding/?status=in_progress
```

```json
[
  {
    "id": "uuid",
    "employee": "João Silva",
    "status": "in_progress",
    "start_date": "2024-01-15",
    "completion_date": null,
    "assigned_to": "manager",
    "checklists": [
      {
        "id": "uuid",
        "title": "Documentação",
        "items": [
          {
            "name": "Coletar CPF",
            "responsible": "manager",
            "is_completed": true,
            "completion_date": "2024-01-16T10:00:00Z"
          }
        ]
      }
    ]
  }
]
```

### Atualizar Item de Checklist

```
PATCH /api/v1/onboarding/items/{id}/
Content-Type: application/json

{
  "is_completed": true
}
```

---

## 🎯 Integrations (Integrações N8N)

### Listar Integrações

```
GET /api/v1/integrations/
```

```json
[
  {
    "id": "uuid",
    "event_type": "job_created",
    "webhook_url": "https://n8n.example.com/webhook/abc123",
    "is_active": true,
    "description": "Notifica quando vaga é criada"
  }
]
```

### Criar Integração

```
POST /api/v1/integrations/
Content-Type: application/json
Authorization: Token admin_token

{
  "event_type": "application_status_changed",
  "webhook_url": "https://n8n.example.com/webhook/xyz789",
  "description": "Notifica quando status da candidatura muda"
}
```

### Listar Logs de Webhook

```
GET /api/v1/integrations/{id}/logs/
```

```json
[
  {
    "id": "uuid",
    "event_type": "job_created",
    "payload": {
      "job_id": "uuid",
      "title": "Dev Python",
      "created_at": "2024-01-15T10:30:00Z"
    },
    "status": "success",
    "response_code": 200,
    "attempts": 1,
    "timestamp": "2024-01-15T10:30:05Z"
  }
]
```

---

## 📊 Audit Logs (Auditoria)

### Listar Logs de Auditoria

```
GET /api/v1/audit-logs/
GET /api/v1/audit-logs/?action=create
GET /api/v1/audit-logs/?entity=job
GET /api/v1/audit-logs/?user=uuid
```

```json
[
  {
    "id": "uuid",
    "user": "admin",
    "action": "create",
    "entity": "job",
    "entity_id": "uuid",
    "entity_name": "Desenvolvedor Python",
    "old_values": null,
    "new_values": {
      "title": "Dev Python",
      "status": "open"
    },
    "ip_address": "192.168.1.1",
    "timestamp": "2024-01-15T10:30:00Z"
  }
]
```

---

## 🔄 Webhooks

### Eventos Disparados

Quando estes eventos ocorrem, um webhook é disparado para todos os N8NIntegration ativos:

| Evento | Quando? | Payload |
|--------|---------|---------|
| `job_created` | Vaga criada | `{job_id, title, status, department}` |
| `job_approved` | Vaga aprovada | `{job_id, title, approver}` |
| `application_created` | Candidatura registrada | `{application_id, job_id, candidate_id}` |
| `application_status_changed` | Status da candidatura muda | `{application_id, status, old_status}` |
| `interview_scheduled` | Entrevista agendada | `{interview_id, candidate_id, type, scheduled_at}` |
| `interview_completed` | Entrevista realizada | `{interview_id, result, score}` |
| `onboarding_started` | Onboarding iniciado | `{process_id, employee_id, assigned_to}` |
| `document_uploaded` | Documento enviado | `{document_id, user_id, type}` |
| `request_created` | Solicitação criada | `{request_id, type, requester_id, status}` |
| `request_approved` | Solicitação aprovada | `{request_id, approver_id}` |

### Formato do Webhook

```bash
POST {webhook_url}
Content-Type: application/json

{
  "event": "job_created",
  "timestamp": "2024-01-15T10:30:00Z",
  "data": {
    "job_id": "uuid",
    "title": "Desenvolvedor Python",
    "status": "open",
    "department": "TI"
  }
}
```

### Response Esperada

```json
{
  "status": "ok",
  "message": "Webhook recebido"
}
```

---

## 🚀 Exemplo de Integração

### Consumir Webhook em Node.js

```javascript
const express = require('express');
const app = express();

app.use(express.json());

// Endpoint que recebe webhooks do RH DSS
app.post('/webhook/rh-dss', (req, res) => {
  const { event, data, timestamp } = req.body;
  
  console.log(`Evento: ${event}`);
  console.log(`Dados: ${JSON.stringify(data)}`);
  console.log(`Timestamp: ${timestamp}`);
  
  // Processar evento
  switch(event) {
    case 'job_created':
      // Sincronizar com seu sistema
      syncJobCreated(data);
      break;
    case 'application_created':
      // Notificar recrutador
      notifyRecruiter(data);
      break;
    default:
      console.log('Evento desconhecido');
  }
  
  // Responder com 200
  res.json({ status: 'ok' });
});

app.listen(3000, () => {
  console.log('Webhook listener na porta 3000');
});
```

### Consumir Webhook em Python

```python
from flask import Flask, request
import json

app = Flask(__name__)

@app.route('/webhook/rh-dss', methods=['POST'])
def handle_webhook():
    data = request.json
    event = data['event']
    payload = data['data']
    timestamp = data['timestamp']
    
    print(f"Evento: {event}")
    print(f"Dados: {json.dumps(payload)}")
    
    # Processar evento
    if event == 'job_created':
        sync_job(payload)
    elif event == 'application_created':
        notify_team(payload)
    
    return {'status': 'ok'}, 200

if __name__ == '__main__':
    app.run(port=3000)
```

---

## 📈 Rate Limiting (Futuro)

```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1705329000
```

---

## ❌ Códigos de Erro

| Código | Significado |
|--------|------------|
| `200` | OK - Requisição bem-sucedida |
| `201` | Created - Recurso criado |
| `204` | No Content - Sucesso, sem conteúdo |
| `400` | Bad Request - Dados inválidos |
| `401` | Unauthorized - Token inválido/expirado |
| `403` | Forbidden - Sem permissão |
| `404` | Not Found - Recurso não encontrado |
| `500` | Server Error - Erro interno |

---

## 📚 Próximas Versões

- [ ] v2.0: REST API completa com DRF
- [ ] v2.1: GraphQL endpoint
- [ ] v2.2: Autenticação OAuth2
- [ ] v2.3: WebSocket para atualizações real-time
- [ ] v3.0: Mobile app com API nativa

---

**API Documentation v1.0 - MVP com Views**

*Última atualização: 2024-01-15*
