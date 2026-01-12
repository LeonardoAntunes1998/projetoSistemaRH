# ⚡ QUICKSTART - Sistema de RH DSS

Iniciando o sistema em 5 minutos.

---

## 📦 Opção 1: Docker (Recomendado)

### 1. Clone/Descompacte

```bash
cd projetoSistemaRH
```

### 2. Crie .env

```bash
cp .env.example .env
# (opcional) editar .env com suas variáveis
```

### 3. Inicie com Docker

```bash
docker-compose up --build
```

Aguarde ~1-2 minutos até aparecer:

```
web  | Starting development server at http://0.0.0.0:8000/
```

### 4. Acesse

- **App**: http://localhost
- **Admin Django**: http://localhost/admin

### 5. Faça Login

```
Usuário: admin
Senha: admin123
```

---

## 🐍 Opção 2: Python Local (Desenvolvimento)

### 1. Crie Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. Instale Dependências

```bash
pip install -r requirements.txt
```

### 3. Configure PostgreSQL

Crie um banco localmente:

```bash
# Windows PowerShell
$env:DB_HOST="localhost"
$env:DB_USER="postgres"
$env:DB_PASSWORD="postgres"
$env:DB_NAME="dss_rh"
```

Ou crie um `.env.local`:

```
DB_HOST=localhost
DB_USER=postgres
DB_PASSWORD=postgres
DB_NAME=dss_rh
```

### 4. Execute Migrações

```bash
python manage.py migrate
python manage.py seed_initial_data
```

### 5. Inicie Servidor

```bash
python manage.py runserver
```

Acesse http://localhost:8000

---

## 🔐 Credenciais Padrão

| Usuário | Senha | Perfil |
|---------|-------|--------|
| **admin** | admin123 | Administrador |
| **manager** | manager123 | RH Gestor |
| **analyst** | analyst123 | RH Analista |
| **officer** | officer123 | Fiscal Contrato |
| **employee** | employee123 | Colaborador |

⚠️ **Mude a senha após primeiro acesso!**

---

## 📋 Primeiro Dia de Uso

### Como Admin

1. **Acesse**: http://localhost/accounts/login/
2. **Login**: admin / admin123
3. **Dashboard**: Veja overview do sistema
4. **Admin Django**: /admin - Configure dados iniciais:
   - Departamentos (já criados)
   - Unidades (já criadas)
   - Cargos
   - Tipos de documentos

### Como RH Manager

1. **Login**: manager / manager123
2. **Ir em**: Vagas → + Nova Vaga
3. **Preencher**:
   - Título: "Desenvolvedor"
   - Cargo, Departamento, Unidade
   - Descrição, Requisitos
4. **Salvar**

### Como Colaborador

1. **Login**: employee / employee123
2. **Ir em**: Documentos → Upload
3. **Upload** de documento (qualquer arquivo)
4. **Ir em**: Solicitações → Nova
5. **Criar** solicitação de férias

---

## 🛠️ Comandos Frequentes

### Docker

```bash
# Ver logs em tempo real
docker-compose logs -f web

# Parar containers
docker-compose down

# Limpar banco de dados
docker-compose down -v && docker-compose up --build

# Executar comando Django
docker-compose exec web python manage.py seed_initial_data
```

### Django Local

```bash
# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Seed de dados
python manage.py seed_initial_data

# Shell Python
python manage.py shell

# Criar user
python manage.py createsuperuser
```

---

## 🐛 Erros Comuns

### "Conexão recusada no banco"

```bash
# Docker
docker-compose logs postgres

# Local
# Verifique se PostgreSQL está rodando
# Windows: Services → PostgreSQL
# Linux/Mac: brew services start postgresql
```

### "Porta 8000 já em uso"

```bash
# Docker
docker-compose down
# Depois
docker-compose up

# Local
python manage.py runserver 8001  # use outra porta
```

### "Erro de migração"

```bash
# Docker
docker-compose exec web python manage.py migrate --fake-initial
docker-compose exec web python manage.py migrate

# Local
python manage.py migrate --fake-initial
python manage.py migrate
```

---

## 📊 Próximos Passos

Após login inicial:

1. ✅ **Criar** departamentos (Admin → Org)
2. ✅ **Criar** cargos
3. ✅ **Testar** fluxo de vaga:
   - Manager cria vaga
   - Analyst registra candidatura
   - Manager aprova
4. ✅ **Testar** onboarding
5. ✅ **Testar** solicitações internas

---

## 📚 Documentação Completa

- **README.md** → Setup e instruções completas
- **MODELS.md** → Descrição de todos os modelos
- **RBAC.md** → Controle de acesso detalhado
- **/admin** → Django admin para gerenciar dados

---

## 🎯 Support

Caso precise de ajuda:

1. Verificar logs: `docker-compose logs -f`
2. Consultar README.md
3. Testar credenciais padrão
4. Resetar com: `docker-compose down -v && docker-compose up --build`

---

**Happy coding! 🚀**
