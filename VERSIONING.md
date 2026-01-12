# 🔢 VERSIONING - Sistema de RH DSS

Política de versionamento, releases e compatibility.

---

## 📌 Versioning Scheme

Usamos **Semantic Versioning (SemVer)** no formato **MAJOR.MINOR.PATCH**

```
MAJOR.MINOR.PATCH[+BUILD]

Exemplo: 1.2.3+20240115
```

### MAJOR (Grande)
Versão maior quando há mudanças **incompatíveis com versão anterior**.

- ❌ Deletar fields de modelo
- ❌ Mudar tipo de campo (CharField → IntegerField)
- ❌ Remover uma app inteira
- ❌ Alterar estrutura de API

Exemplo: 1.0.0 → 2.0.0

### MINOR (Média)
Versão menor quando há **novas funcionalidades** que são backward compatible.

- ✅ Adicionar novo field opcional
- ✅ Adicionar novo view/modelo
- ✅ Adicionar novo role/permissão
- ✅ Novo endpoint API

Exemplo: 1.0.0 → 1.1.0

### PATCH (Pequeno)
Versão patch quando há **bug fixes** ou melhorias de performance.

- ✅ Corrigir typo em template
- ✅ Corrigir SQL injection risk
- ✅ Melhorar index de database
- ✅ Atualizar dependência patch

Exemplo: 1.0.0 → 1.0.1

---

## 📅 Release Calendar

### Schedule

| Tipo | Frequência | Exemplo |
|------|-----------|---------|
| PATCH | A cada 1-2 semanas | v1.0.1, v1.0.2 |
| MINOR | A cada mês | v1.1.0, v1.2.0 |
| MAJOR | A cada 6 meses | v2.0.0 |

### Support Timeline

```
v1.0.0 (Released: Jan 2024)
├─ v1.0.x patches: Support até Jan 2025
├─ v1.1.0 (Released: Feb 2024)
├─ v1.2.0 (Released: Mar 2024)
└─ LTS até Mar 2026 (2 anos)

v2.0.0 (Released: Jul 2024)
├─ v2.0.x patches: Support até Jul 2025
└─ LTS até Jul 2026 (2 anos)
```

---

## 🔗 Version Compatibility

### Backward Compatibility

✅ **Mantida em MINOR**
- Antigos dados continuam funcionando
- Migrations automáticas
- APIs antigas continuam funcionando

❌ **Quebrada em MAJOR**
- Mudanças estruturais permitidas
- Migrations com perda de dados devem ser documentadas
- Fase de deprecation antes de remover (2+ versions)

### Database Compatibility

```
v1.0.0 database
    ↓ (Migration)
v1.1.0 database ← Compatível de volta
    ↓ (Migration)
v1.2.0 database ← Compatível de volta
    ↓ (Migration)
v2.0.0 database ← NÃO compatível de volta
```

### Dependency Versions

Manter compatibilidade com:

| Package | Versão | Suportadas |
|---------|--------|-----------|
| Django | 4.2.x | 4.2.8, 4.2.9, ... |
| Python | 3.11+ | 3.11, 3.12 |
| PostgreSQL | 13+ | 13, 14, 15, 16 |

---

## 🏷️ Version Tags

### Git Tags

```bash
# Release tag
git tag -a v1.2.3 -m "Release version 1.2.3"

# Pre-release tag
git tag -a v1.2.0-beta.1 -m "Beta release"
git tag -a v1.2.0-rc.1 -m "Release candidate"

# Push tags
git push origin --tags
```

### Pré-releases

```
v1.2.0-alpha.1    # Alpha (early, may be unstable)
v1.2.0-beta.1     # Beta (feature complete, testing)
v1.2.0-rc.1       # Release Candidate (ready for release)
v1.2.0            # Stable Release
```

---

## 📝 CHANGELOG Entry

Para cada release, adicionar em [CHANGELOG.md](CHANGELOG.md):

```markdown
## [1.2.3] - 2024-02-15

### ✨ Added
- Nova feature X
- Nova permissão Y

### 🔧 Changed
- Refactor em Z
- Melhorada performance em Q

### 🐛 Fixed
- Corrigido bug em A
- Corrigido bug em B

### ⚠️ Deprecated
- Campo X será removido em v2.0.0

### 🔒 Security
- Corrigida vulnerability em X

### 📚 Documentation
- Atualizado README
- Novo guia de contribuição
```

---

## 🚀 Release Process

### 1. Preparação (2-3 dias antes)

```bash
# Atualizar CHANGELOG
vim CHANGELOG.md
# Adicionar seção [X.Y.Z] - Data

# Atualizar version string
vim config/settings.py
# __version__ = '1.2.3'

# Run tests
python manage.py test

# Build documentation
# Atualizar README, DEPLOYMENT, etc se necessário
```

### 2. Release (Dia da release)

```bash
# Commit
git add -A
git commit -m "chore: Bump version to 1.2.3"

# Tag
git tag -a v1.2.3 -m "Release version 1.2.3"

# Push
git push origin main
git push origin --tags

# Docker image (opcional)
docker build -t dss-rh:1.2.3 .
docker tag dss-rh:1.2.3 dss-rh:latest
docker push dss-rh:1.2.3
docker push dss-rh:latest
```

### 3. Pós-release (Dia seguinte)

```bash
# Criar release notes no GitHub

# Notificar usuários
# Email, changelog, etc

# Start next version development
# Criar branch develop-1.3.0
```

---

## 🔄 Upgrade Path

### De v1.0.0 para v1.1.0

```bash
# Baixar código
git pull origin main
git checkout v1.1.0

# Migrações
python manage.py migrate

# Testar
python manage.py test

# Reiniciar
docker-compose restart web
```

**Zero downtime** - Aplicação continua rodando durante upgrade.

### De v1.x para v2.0.0

```bash
# IMPORTANTE: Backup antes!
docker-compose exec postgres pg_dump dss_rh > backup_v1.sql

# Baixar código
git checkout v2.0.0

# Ler changelog para mudanças incompatíveis
# Pode ter passos manuais!

# Migrations
python manage.py migrate

# Testar em staging first!
```

**Pode ter downtime** - Possíveis mudanças estruturais.

---

## 🐛 Hotfix Process

Para bug crítico em produção:

```bash
# Criar branch hotfix
git checkout -b hotfix/v1.0.1 v1.0.0

# Fix o bug
vim app/accounts/views.py
# Fix...

# Test
python manage.py test app.accounts

# Commit
git commit -m "fix: Corrigir crítico bug em login"

# Tag
git tag -a v1.0.1 -m "Hotfix release"

# Merge em main e develop
git checkout main
git merge hotfix/v1.0.1
git push origin main
git push origin --tags

# Cleanup
git branch -d hotfix/v1.0.1
```

---

## 📦 Distribution

### PyPI (Futuro)

```bash
# Se publicar como package
pip install sistema-rh

# In setup.py
version='1.2.3',
```

### Docker Hub (Futuro)

```bash
docker pull seu-usuario/sistema-rh:1.2.3
docker pull seu-usuario/sistema-rh:latest
docker run seu-usuario/sistema-rh:1.2.3
```

### GitHub Releases

Automaticamente criado quando push tag:
```
https://github.com/seu-repo/releases/tag/v1.2.3
```

---

## 📊 Version Comparison

Checklist para validar mudança de versão:

### Patch (v1.0.0 → v1.0.1)
- [ ] Nenhuma mudança em models
- [ ] Nenhuma mudança em views
- [ ] Somente bug fixes e melhorias
- [ ] Migration não necessária (ou apenas dados)
- [ ] Todos os testes passam
- [ ] Sem breaking changes

### Minor (v1.0.0 → v1.1.0)
- [ ] Backward compatible
- [ ] Novos models/views ok
- [ ] Campos novos são opcionais
- [ ] Migrations criadas
- [ ] Todos os testes passam
- [ ] Documentação atualizada
- [ ] Sem mudanças em APIs públicas

### Major (v1.0.0 → v2.0.0)
- [ ] Breaking changes documentadas
- [ ] Deprecation path de 2+ minor versions
- [ ] Migration guide escrito
- [ ] Novos testes para novo comportamento
- [ ] Documentação completamente atualizada
- [ ] CHANGELOG com seção "BREAKING CHANGES"

---

## 🔐 Version Security

### Security Fixes

- **Criticidade Alta**: Patch release imediato
  - Exemplo: SQL injection descoberto em v1.2.0
  - Solução: v1.2.1 lançado em <24h

- **Criticidade Média**: Próximo release
  - Exemplo: XSS risk em template
  - Solução: v1.3.0 agendado

- **Criticidade Baixa**: Próximo patch
  - Exemplo: Typo em mensagem
  - Solução: v1.2.4

### Security Policy

```
Supported Versions (Recebenm security updates):
- v1.0.x (até Jan 2025)
- v1.1.x (até Jan 2025)
- v1.2.x (até Mar 2025)
- v2.0.x (até Jul 2025)

Unsupported Versions:
- v1.0.0-pre releases
- Qualquer versão > 1 ano sem updates
```

---

## 📋 Checklist de Release

- [ ] Código revisado e testado
- [ ] Todos os testes passam
- [ ] CHANGELOG atualizado
- [ ] Version string atualizado
- [ ] Documentação atualizada (se necessário)
- [ ] Dependencies atualizadas (se MINOR/MAJOR)
- [ ] Migrations testadas
- [ ] Docker image buildado e testado
- [ ] Git commit e tag criados
- [ ] GitHub release criado
- [ ] Release notes publicadas
- [ ] Deployment em staging validado
- [ ] Backup feito (antes de MAJOR)

---

## 🔗 Related Documents

- [CHANGELOG.md](CHANGELOG.md) - Histórico de mudanças
- [CONTRIBUTING.md](CONTRIBUTING.md#-fluxo-de-desenvolvimento) - Como contribuir
- [DEPLOYMENT.md](DEPLOYMENT.md) - Upgrade em produção
- [README.md](README.md) - Versão atual

---

**Última atualização**: Janeiro de 2024

**Policy Version**: 1.0

*Semver ref: https://semver.org/*

