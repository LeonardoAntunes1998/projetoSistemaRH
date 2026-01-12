#!/usr/bin/env python
"""
Health Check - Valida estrutura do projeto Sistema de RH DSS
Executar: python health_check.py
"""

import os
import sys
from pathlib import Path

def check_directory_structure():
    """Verifica estrutura de diretórios"""
    print("\n📁 Verificando Estrutura de Diretórios...")
    
    required_dirs = [
        'config',
        'app/accounts',
        'app/org',
        'app/recruitment',
        'app/onboarding',
        'app/documents',
        'app/requests',
        'app/contracts',
        'app/auditing',
        'app/integrations',
        'app/core',
        'templates',
        'static',
        'media',
    ]
    
    missing = []
    for directory in required_dirs:
        path = Path(directory)
        if not path.exists():
            missing.append(directory)
            print(f"  ❌ {directory}")
        else:
            print(f"  ✅ {directory}")
    
    return len(missing) == 0

def check_files():
    """Verifica arquivos críticos"""
    print("\n📄 Verificando Arquivos Críticos...")
    
    required_files = [
        'manage.py',
        'requirements.txt',
        '.env.example',
        'Dockerfile',
        'docker-compose.yml',
        'nginx.conf',
        'config/settings.py',
        'config/urls.py',
        'config/wsgi.py',
        'README.md',
        'MODELS.md',
        'RBAC.md',
        'QUICKSTART.md',
    ]
    
    missing = []
    for file in required_files:
        path = Path(file)
        if not path.exists():
            missing.append(file)
            print(f"  ❌ {file}")
        else:
            print(f"  ✅ {file}")
    
    return len(missing) == 0

def check_apps():
    """Verifica arquivos em cada app"""
    print("\n🔧 Verificando Apps...")
    
    apps = [
        'accounts', 'org', 'recruitment', 'onboarding', 
        'documents', 'requests', 'contracts', 'auditing', 
        'integrations', 'core'
    ]
    
    required_files = ['__init__.py', 'models.py', 'views.py', 'urls.py', 'apps.py']
    
    all_ok = True
    for app in apps:
        app_path = Path(f'app/{app}')
        print(f"\n  App: {app}/")
        
        for file in required_files:
            file_path = app_path / file
            if not file_path.exists():
                print(f"    ❌ {file}")
                all_ok = False
            else:
                print(f"    ✅ {file}")
    
    return all_ok

def check_templates():
    """Verifica templates"""
    print("\n🎨 Verificando Templates...")
    
    template_dirs = [
        'templates',
        'templates/accounts',
        'templates/recruitment',
        'templates/onboarding',
        'templates/documents',
        'templates/requests',
        'templates/contracts',
        'templates/auditing',
        'templates/integrations',
        'templates/core',
    ]
    
    for template_dir in template_dirs:
        path = Path(template_dir)
        if path.exists():
            # Contar HTMLs
            html_files = list(path.glob('*.html'))
            count = len(html_files)
            if count > 0:
                print(f"  ✅ {template_dir}/ ({count} templates)")
            else:
                print(f"  ⚠️ {template_dir}/ (vazio)")
        else:
            print(f"  ❌ {template_dir}/ (não existe)")

def check_python_syntax():
    """Verifica sintaxe Python"""
    print("\n🐍 Verificando Sintaxe Python...")
    
    import py_compile
    python_files = list(Path('app').rglob('*.py'))
    python_files += list(Path('config').rglob('*.py'))
    python_files += [Path('manage.py')]
    
    errors = []
    for file in python_files:
        try:
            py_compile.compile(str(file), doraise=True)
            print(f"  ✅ {file}")
        except py_compile.PyCompileError as e:
            print(f"  ❌ {file}")
            errors.append(str(e))
    
    if errors:
        print("\n  Erros encontrados:")
        for error in errors:
            print(f"    - {error}")
        return False
    
    return True

def check_django_import():
    """Verifica se Django imports funcionam"""
    print("\n🔗 Verificando Django Imports...")
    
    try:
        import django
        print(f"  ✅ Django {django.__version__} instalado")
    except ImportError:
        print(f"  ❌ Django não encontrado")
        print("     Execute: pip install -r requirements.txt")
        return False
    
    try:
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
        import django
        django.setup()
        
        from django.apps import apps
        print(f"  ✅ Django inicializado corretamente")
        
        # Listar apps instalados
        installed_apps = [app.name for app in apps.get_app_configs()]
        print(f"  ✅ {len(installed_apps)} apps carregados")
        
        return True
    except Exception as e:
        print(f"  ❌ Erro ao inicializar Django: {e}")
        return False

def main():
    """Executa todos os checks"""
    print("=" * 60)
    print("🏥 HEALTH CHECK - Sistema de RH DSS")
    print("=" * 60)
    
    results = {
        'Estrutura de Diretórios': check_directory_structure(),
        'Arquivos Críticos': check_files(),
        'Apps': check_apps(),
    }
    
    check_templates()
    
    try:
        results['Sintaxe Python'] = check_python_syntax()
    except Exception as e:
        print(f"⚠️ Erro ao verificar sintaxe: {e}")
        results['Sintaxe Python'] = False
    
    try:
        results['Django Import'] = check_django_import()
    except Exception as e:
        print(f"⚠️ Erro ao verificar Django: {e}")
        results['Django Import'] = False
    
    # Resumo
    print("\n" + "=" * 60)
    print("📊 RESUMO")
    print("=" * 60)
    
    for check, result in results.items():
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"{check:.<40} {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ TUDO OK! Projeto pronto para uso.")
        print("\nPróximos passos:")
        print("  1. docker-compose up --build")
        print("  2. docker-compose exec web python manage.py seed_initial_data")
        print("  3. Acesse http://localhost")
        print("  4. Login: admin / admin123")
        return 0
    else:
        print("❌ Alguns checks falharam. Revise os erros acima.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
