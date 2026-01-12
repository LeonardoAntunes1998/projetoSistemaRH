# 🆘 SUPPORT - Sistema de RH DSS

Canais de suporte, FAQ e como obter ajuda.

---

## 📞 Canais de Suporte

### 🐛 Bugs & Issues

**Onde reportar?**

1. **GitHub Issues** (recomendado)
   - Vá para: https://github.com/seu-repo/issues
   - Clique em "New Issue"
   - Use template de bug report

2. **Email**
   - support@seu-dominio.com
   - Assunto: "[BUG] Descrição do problema"

### 💡 Feature Requests

1. **GitHub Discussions**
   - Abra uma discussão
   - Label: `enhancement`

2. **GitHub Issues**
   - Use template de feature request
   - Descreva o caso de uso

### ❓ Perguntas Gerais

1. **Documentação**
   - Procure em [INDEX.md](INDEX.md)
   - Leia [README.md](README.md)
   - Consulte [GLOSSARY.md](GLOSSARY.md)

2. **Stack Overflow**
   - Tag: `django` `postgresql`
   - Forneça minimal reproducible example

3. **Email**
   - help@seu-dominio.com
   - Descreva o problema claramente

---

## 🚨 Reportar Bug

### Informações Necessárias

```markdown
## Description
Uma linha descrevendo o bug

## Steps to Reproduce
1. Faça login como [role]
2. Vá para [página]
3. Clique em [botão]
4. Veja o erro

## Expected Behavior
O que deveria acontecer

## Actual Behavior
O que realmente aconteceu

## Error Message
```
Erro exato aqui
```

## Environment
- **OS**: Windows / Linux / Mac
- **Python**: 3.11
- **Django**: 4.2.8
- **PostgreSQL**: 15
- **Docker**: Yes / No
- **App Version**: v1.0.0

## Screenshots
[Anexe imagem do erro se relevante]
```

### Exemplo Bom

```
## Bug: Login não funciona com caracteres especiais

### Steps to Reproduce
1. Login form abrir
2. Username: teste@email.com
3. Password: P@ssw0rd!
4. Clique Login
5. Erro 500

### Expected
Deveria fazer login normalmente

### Actual
Erro 500: invalid character in password

### Environment
- OS: Windows 10
- Python: 3.11
- App: v1.0.0
- Docker: Sim
```

---

## 📋 FAQ (Perguntas Frequentes)

### Setup & Instalação

**P: Como instalo localmente?**

R: Veja [QUICKSTART.md](QUICKSTART.md) → Opção 2 (Python Local)

**P: Docker não funciona, diz porta em uso**

R: Mude a porta no docker-compose.yml:
```yaml
ports:
  - "8001:8000"  # Mudou de 8000 para 8001
```

**P: Banco de dados não conecta**

R: Verifique:
1. PostgreSQL está rodando?
2. Credenciais em .env estão corretas?
3. DB_HOST está certo (localhost, postgres, etc)?

**P: ModuleNotFoundError ao rodar manage.py**

R: Execute:
```bash
pip install -r requirements.txt
```

---

### Autenticação & Permissões

**P: Esqueço a senha. Como resetar?**

R: Se admin:
```bash
python manage.py changepassword admin
```

Se outro user:
```bash
python manage.py shell
from app.accounts.models import User
user = User.objects.get(username='username')
user.set_password('newpassword')
user.save()
exit()
```

**P: Como faço um novo usuário?**

R: Via admin ou:
```bash
python manage.py createsuperuser
```

**P: Não consigo acessar seção de vagas**

R: Verifique seu role:
1. Login como admin
2. Vá a /admin
3. Edite seu user
4. Change role para `rh_manager`
5. Salve

**P: "403 Forbidden" em tudo**

R: Seu role não tem permissão. Peça admin para mudar seu role ou contato suporte.

---

### Documentos & Upload

**P: Upload de arquivo não funciona**

R: Verifique:
1. Arquivo é válido? (não corrompido)
2. Tamanho < 100MB?
3. Permissões de /media?

```bash
chmod -R 755 media/
```

**P: Documento rejeitado. Por quê?**

R: Possíveis motivos:
- Arquivo corrompido
- Tipo de arquivo não permitido
- Documento expirado
- Necessário validação adicional

Entre em contato com RH.

---

### Solicitações & Aprovações

**P: Criou solicitação mas sumiu**

R: Solicitações ficam em "pending". Verifique:
1. Vá em Solicitações → Listar
2. Filtre por status "Pendente"
3. Se não vê, pode ter sido rejeitada

**P: Por que minha solicitação foi rejeitada?**

R: Verifique notificações ou contate seu gerente:
1. Clique em seu nome (canto superior)
2. Veja "Histórico de Solicitações"
3. Clique na rejeitada para ver motivo

---

### Recrutamento

**P: Criei vaga mas não aparece**

R: Status da vaga pode ser "draft":
1. Vá em Vagas
2. Abra a vaga criada
3. Mude status para "open"
4. Salve

**P: Candidato registrado desaparece**

R: Candidatos podem ser:
- Deletados por admin
- Movidos para "Waiting List"
- Arquivo/Inativo

Procure em Candidatos com filtro de status.

**P: Não consigo agendar entrevista**

R: Verifique:
1. Candidatura está em status "interview_scheduled"?
2. Data/hora estão no futuro?
3. Role permite agendar? (rh_manager, analyst)

---

### Performance & Lentidão

**P: Sistema lento**

R: Verifique:
1. Internet conexão está boa?
2. Servidor está respondendo? (check docker logs)
3. Banco está ok?

```bash
docker-compose logs postgres | tail -20
```

**P: Página leva 10+ segundos para carregar**

R: Possíveis causas:
- Muitos registros (10k+)
- Query lenta no banco
- Servidor sobrecarregado

Contate admin/devops.

---

### Docker & Deploy

**P: Docker image buildando demora muito**

R: Normal. Primeira vez leva 5-10 minutos. Próximas são mais rápidas.

Use `docker-compose up` para rebuild incremental.

**P: Contêiner keeps restarting**

R: Verifique logs:
```bash
docker-compose logs -f web
```

Procure por:
- ImportError (dependência faltando)
- Database connection error
- Syntax error em código Python

**P: Espaço em disco cheio**

R: Limpe:
```bash
docker system prune -a
rm -rf media/  # Cuidado! Apaga uploads
```

---

### Dados & Backup

**P: Apaguei dados por acidente**

R: Se fez backup:
```bash
docker-compose exec -T postgres psql -U postgres dss_rh < backup_anterior.sql
```

Se não fez backup, dados foram perdidos. Implante backups automáticos.

**P: Como faço backup?**

R: Manual:
```bash
docker-compose exec postgres pg_dump -U postgres dss_rh > backup_$(date +%Y%m%d).sql
```

Automático: Configure cron job em DEPLOYMENT.md

---

### Segurança & Acesso

**P: Posso deletar usuário?**

R: Não recomendado. Melhor "inativar":

Via admin ou:
```bash
python manage.py shell
from app.accounts.models import User
user = User.objects.get(username='username')
user.is_active = False
user.save()
```

**P: Como vejo quem acessou o quê?**

R: Audit logs (admin only):
1. Login como admin
2. Vá em /auditing/logs/
3. Filtre por usuário, ação, data

**P: Esqueci de 2FA, como resetar?**

R: 2FA não está implementado em v1.0. Planejado para v1.1.

---

## 🔧 Troubleshooting

### Problema: Erro 500

**Solução:**

1. Verifique logs:
```bash
docker-compose logs -f web | head -50
```

2. Procure por:
- ImportError
- SyntaxError
- IntegrityError
- OperationalError

3. Se banco:
```bash
docker-compose logs postgres
python manage.py migrate
```

### Problema: Tempo limite (Timeout)

**Solução:**

1. Query lenta:
```bash
# No admin ou shell
from django.db import connection
from django.test.utils import CaptureQueriesContext

with CaptureQueriesContext(connection) as queries:
    User.objects.all()  # Sua query

for q in queries:
    print(q['time'], q['sql'])
```

2. Aumentar timeout:
```python
# settings.py
DATABASES['default']['CONN_MAX_AGE'] = 600
```

### Problema: Arquivo não salva

**Solução:**

1. Permissões:
```bash
docker-compose exec web chmod -R 755 media/
```

2. Espaço em disco:
```bash
df -h
```

3. Tipo de arquivo:
```python
# settings.py
ALLOWED_FILE_EXTENSIONS = ['pdf', 'doc', 'docx', 'jpg', 'png']
```

---

## 📞 Contatos de Suporte

### Equipe Interna

| Papel | Email | Horário |
|-------|-------|---------|
| Admin | admin@seu-dominio.com | Horário comercial |
| RH Manager | rh@seu-dominio.com | 9-18h |
| Tech Support | tech@seu-dominio.com | Horário comercial |

### Suporte Externo

| Canal | Disponibilidade | Tempo Resposta |
|-------|-----------------|----------------|
| GitHub Issues | 24/7 | 48h |
| Email | 24/7 | 24h |
| Stack Overflow | 24/7 | Comunidade |

### Emergência

**Sistema fora do ar?**

1. Contate tech@seu-dominio.com
2. Marque como "CRÍTICO" no assunto
3. Inclua todos os logs relevantes

---

## 📚 Documentação de Suporte

| Tópico | Documento |
|--------|-----------|
| Começar | [QUICKSTART.md](QUICKSTART.md) |
| Entender | [README.md](README.md) |
| Segurança | [RBAC.md](RBAC.md) |
| Dados | [MODELS.md](MODELS.md) |
| Desenvolver | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Deploy | [DEPLOYMENT.md](DEPLOYMENT.md) |
| API | [API_REFERENCE.md](API_REFERENCE.md) |
| Termos | [GLOSSARY.md](GLOSSARY.md) |
| Versões | [VERSIONING.md](VERSIONING.md) |
| Índice | [INDEX.md](INDEX.md) |

---

## ✅ Self-Service Checklist

Antes de contatar suporte, tente:

- [ ] Procurei em [INDEX.md](INDEX.md)?
- [ ] Procurei em [README.md](README.md) Troubleshooting?
- [ ] Rodei `health_check.py`?
- [ ] Verifiquei logs: `docker-compose logs -f`?
- [ ] Rebootei o container: `docker-compose restart`?
- [ ] Cleani cache: `docker-compose down -v && docker-compose up`?
- [ ] Procurei em GitHub Issues?
- [ ] Procurei em Stack Overflow?
- [ ] Li [CONTRIBUTING.md](CONTRIBUTING.md) Debug section?

---

## 🎓 Resources

### Django
- Docs: https://docs.djangoproject.com/
- Forum: https://forum.djangoproject.com/
- Slack: https://djangocommunity.slack.com/

### PostgreSQL
- Docs: https://www.postgresql.org/docs/
- Forum: https://www.postgresql.org/community/

### Docker
- Docs: https://docs.docker.com/
- Hub: https://hub.docker.com/

### Python
- Docs: https://docs.python.org/
- Stackoverflow: Stack Overflow (tag:python)

---

## 📞 Feedback

Gostou? Não gostou? Deixe feedback:

1. **GitHub Discussions** - Feature requests
2. **GitHub Issues** - Bugs
3. **Email** - Feedback geral
4. **Survey** (quando disponível)

---

**Última atualização**: Janeiro de 2024

**Versão**: 1.0

**Tempo médio de resposta**: 24 horas

*Precisando de ajuda? Escolha um canal acima e nos conte seu problema! 🚀*
