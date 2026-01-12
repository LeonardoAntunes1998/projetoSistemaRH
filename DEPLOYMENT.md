# 🚀 DEPLOYMENT - Sistema de RH DSS

Guia para colocar o sistema em produção.

---

## 📋 Checklist Pré-Produção

### Segurança

- [ ] Mudar `SECRET_KEY` em `config/settings.py` para um valor seguro
  ```python
  from django.core.management.utils import get_random_secret_key
  SECRET_KEY = get_random_secret_key()
  ```

- [ ] Definir `DEBUG = False` em `config/settings.py`

- [ ] Adicionar domínio em `ALLOWED_HOSTS`:
  ```python
  ALLOWED_HOSTS = ['seu-dominio.com', 'www.seu-dominio.com']
  ```

- [ ] Configurar `CSRF_TRUSTED_ORIGINS`:
  ```python
  CSRF_TRUSTED_ORIGINS = [
      'https://seu-dominio.com',
      'https://www.seu-dominio.com'
  ]
  ```

- [ ] Configurar HTTPS no nginx (comentado em nginx.conf)

- [ ] Definir senha forte para admin:
  ```bash
  docker-compose exec web python manage.py changepassword admin
  ```

### Performance

- [ ] Configurar collectstatic:
  ```bash
  docker-compose exec web python manage.py collectstatic --noinput
  ```

- [ ] Ativar compressão gzip no nginx (padrão ativo)

- [ ] Configurar cache (Redis opcional)

### Backup

- [ ] Setup automático de backup do PostgreSQL
- [ ] Documentar processo de restore

---

## 🐳 Deployment com Docker

### 1. Preparar Servidor

Requisitos:
- Docker >= 20.10
- Docker Compose >= 1.29
- 2GB RAM mínimo
- 10GB disco

```bash
# Atualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

### 2. Clonar/Upload do Projeto

```bash
git clone seu-repositorio.git dss-rh
cd dss-rh
```

### 3. Configurar .env

```bash
cp .env.example .env

# Editar .env com valores de produção
nano .env
```

**Valores críticos a mudar:**

```env
# Django
DEBUG=False
SECRET_KEY=seu-random-key-aqui
ALLOWED_HOSTS=seu-dominio.com,www.seu-dominio.com

# Database
DB_HOST=postgres
DB_PORT=5432
DB_NAME=dss_rh_prod
DB_USER=postgres
DB_PASSWORD=SENHA_SUPER_SEGURA_AQUI

# N8N
N8N_API_URL=https://seu-n8n.com/webhook
N8N_API_KEY=sua-chave-api

# Email
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.seu-email.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=seu-email@seu-dominio.com
EMAIL_HOST_PASSWORD=SENHA_EMAIL_AQUI
```

### 4. Construir e Iniciar

```bash
# Build inicial (pode levar 5-10 minutos)
docker-compose up --build -d

# Verificar status
docker-compose ps

# Ver logs
docker-compose logs -f web
docker-compose logs -f postgres
docker-compose logs -f nginx
```

### 5. Migrations e Seed

```bash
# Aplicar migrações
docker-compose exec web python manage.py migrate

# Seed dados iniciais
docker-compose exec web python manage.py seed_initial_data

# Criar user admin (opcional, se não usou seed)
docker-compose exec web python manage.py createsuperuser
```

### 6. Testar

```bash
# Test health endpoint (sem autenticação)
curl http://seu-dominio.com/health

# Acessar login
http://seu-dominio.com/accounts/login/
```

---

## 🔒 Configuração HTTPS com Let's Encrypt

### Com Certbot

```bash
# Instalar certbot
sudo apt install certbot python3-certbot-nginx

# Gerar certificado
sudo certbot certonly --standalone -d seu-dominio.com -d www.seu-dominio.com

# Certificado salvo em: /etc/letsencrypt/live/seu-dominio.com/
```

### Atualizar nginx.conf

```nginx
# ANTES (comentado)
# ssl_certificate /etc/letsencrypt/live/seu-dominio.com/fullchain.pem;
# ssl_certificate_key /etc/letsencrypt/live/seu-dominio.com/privkey.pem;

# DEPOIS (ativo)
ssl_certificate /etc/letsencrypt/live/seu-dominio.com/fullchain.pem;
ssl_certificate_key /etc/letsencrypt/live/seu-dominio.com/privkey.pem;

# Redirecionar HTTP para HTTPS
server {
    listen 80;
    server_name seu-dominio.com www.seu-dominio.com;
    return 301 https://$server_name$request_uri;
}
```

### Atualizar docker-compose.yml

```yaml
services:
  nginx:
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro
      - /etc/letsencrypt:/etc/letsencrypt:ro  # Adicionar
```

### Renovação automática

```bash
# Criar script
sudo nano /etc/letsencrypt/renewal-hook.sh

#!/bin/bash
docker-compose -f /caminho/para/docker-compose.yml restart nginx
```

---

## 🔄 Backup e Recovery

### Backup PostgreSQL

```bash
# Backup manual
docker-compose exec postgres pg_dump -U postgres dss_rh_prod > backup.sql

# Restaurar
docker-compose exec -T postgres psql -U postgres dss_rh_prod < backup.sql

# Backup automático (cron)
0 2 * * * cd /home/user/dss-rh && docker-compose exec -T postgres pg_dump -U postgres dss_rh_prod > /backups/dss_rh_$(date +\%Y\%m\%d).sql
```

### Backup de Arquivos

```bash
# Arquivos enviados por usuários
tar -czf media_backup.tar.gz media/

# Completo (code + db + media)
tar -czf dss_backup_$(date +%Y%m%d).tar.gz \
  app/ config/ templates/ static/ manage.py \
  media/ backup.sql requirements.txt
```

### Recovery

```bash
# Se perdeu banco
docker-compose down
docker volume rm dss-rh_postgres_data  # ⚠️ CUIDADO!
docker-compose up -d
docker-compose exec -T postgres psql -U postgres dss_rh_prod < backup.sql

# Se perdeu arquivos
tar -xzf media_backup.tar.gz
docker-compose restart web
```

---

## 📊 Monitoramento

### Verificar Saúde

```bash
# Status dos containers
docker-compose ps

# Logs em tempo real
docker-compose logs -f web --tail 50

# Uso de recursos
docker stats

# Banco de dados
docker-compose exec postgres psql -U postgres -d dss_rh_prod -c "SELECT COUNT(*) as total_registros FROM accounts_user;"
```

### Alertas

```bash
# Verificar disco
df -h

# Verificar memória
free -h

# Logs de erro
docker-compose logs web | grep ERROR
```

---

## 🔄 Updates e Manutenção

### Atualizar Código

```bash
# Pull da última versão
git pull origin main

# Rebuild
docker-compose down
docker-compose up --build -d

# Migrations (se houver)
docker-compose exec web python manage.py migrate

# Collectstatic
docker-compose exec web python manage.py collectstatic --noinput
```

### Atualizar Dependências

```bash
# No requirements.txt
pip list --outdated

# Após atualizar requirements.txt
docker-compose up --build -d
```

### Manutenção Preventiva

```bash
# Limpeza mensal
docker system prune -a

# Rotação de logs (automático em docker-compose)
# Limite em docker-compose.yml:
logging:
  driver: "json-file"
  options:
    max-size: "10m"
    max-file: "3"
```

---

## 🚨 Troubleshooting Produção

### Problema: Container web morre

```bash
# Ver erro
docker-compose logs web

# Verificar:
# 1. Banco está up?
docker-compose logs postgres

# 2. Migrations ok?
docker-compose exec web python manage.py migrate --check

# 3. Secret key válida?
# Editar .env e resetar:
docker-compose restart web
```

### Problema: Banco lento

```bash
# Verificar conexões
docker-compose exec postgres psql -U postgres -c "SELECT count(*) FROM pg_stat_activity;"

# Matar conexões antigas
docker-compose exec postgres psql -U postgres -c "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE pid <> pg_backend_pid() AND state = 'idle';"

# Criar índices
docker-compose exec web python manage.py sqlsequencereset app_name | docker-compose exec -T postgres psql -U postgres dss_rh_prod
```

### Problema: Arquivos não salvam

```bash
# Verificar permissões de media
docker-compose exec web ls -la media/

# Resetar permissões
docker-compose exec web chmod -R 755 media/
docker-compose exec web chown -R www-data:www-data media/
```

### Problema: Email não envia

```bash
# Testar configuração
docker-compose exec web python manage.py shell
```

```python
from django.core.mail import send_mail
send_mail(
    'Test Email',
    'This is a test.',
    'from@example.com',
    ['to@example.com'],
)
# Verificar logs para erros
```

---

## 📈 Performance Tuning

### Gunicorn Workers

```bash
# Aumentar workers (nginx.conf)
# cores * 2 + 1
# Para 4 cores: 9 workers

environment:
  GUNICORN_WORKERS=9
```

### Cache Redis (Opcional)

```yaml
# Adicionar em docker-compose.yml
redis:
  image: redis:latest
  ports:
    - "6379:6379"
  volumes:
    - redis_data:/data

# Em settings.py
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://redis:6379/1',
    }
}
```

### Database Tuning

```sql
-- Aumentar shared_buffers (para servidor com 8GB+)
-- Em docker-compose.yml
command: "-c shared_buffers=256MB -c effective_cache_size=2GB"

-- Verificar query slow
docker-compose exec postgres psql -U postgres dss_rh_prod -c "SELECT * FROM pg_stat_statements ORDER BY mean_time DESC LIMIT 10;"
```

---

## 📞 Support / Escalação

Erros críticos?

1. **Verificar logs**: `docker-compose logs -f web`
2. **Rollback**: Usar versão anterior do código + banco backup
3. **Contato**: Suporte técnico ou issue no repositório

---

**Sucesso no deployment! 🎉**
