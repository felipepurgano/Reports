from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from apps.auth.models import Role, UserProfile, Permission


class Command(BaseCommand):
    help = 'Inicializa a aplicação criando roles, permissões e usuário admin'

    def handle(self, *args, **options):
        self.stdout.write('Inicializando aplicação...')

        # Criar permissões
        permissions_data = [
            ('create_queries', 'Criar e editar SELECTs', 'Permite criar, editar e validar consultas SQL'),
            ('view_download', 'Visualizar e baixar relatórios', 'Permite visualizar e fazer download de relatórios'),
            ('manage_extensions', 'Alterar extensões de relatórios', 'Permite alterar formatos de exportação'),
            ('manage_connections', 'Gerenciar conexões com banco de dados', 'Permite adicionar, editar e testar conexões'),
            ('manage_users', 'Gerenciar usuários e permissões', 'Permite criar, editar usuários e atribuir permissões'),
            ('delete_reports', 'Deletar relatórios', 'Permite deletar relatórios do sistema'),
        ]
        
        self.stdout.write('\n📋 Criando permissões...')
        for code, name, description in permissions_data:
            perm, created = Permission.objects.get_or_create(
                code=code,
                defaults={'name': name, 'description': description}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {name}'))
            else:
                self.stdout.write(f'  → {name} (já existe)')

        # Criar roles
        self.stdout.write('\n👤 Criando roles...')
        roles = ['ADMIN', 'TI', 'USUARIO']
        for role_name in roles:
            role, created = Role.objects.get_or_create(name=role_name)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Role "{role_name}" criada'))
            else:
                self.stdout.write(f'Role "{role_name}" já existe')

        # Criar usuário admin com todas as permissões
        admin_role = Role.objects.get(name='ADMIN')
        
        self.stdout.write('\n👨‍💼 Criando usuários...')
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_user(
                username='admin',
                email='admin@relatorios.local',
                password='admin123',
                is_superuser=True,
                is_staff=True
            )
            profile = UserProfile.objects.create(user=admin_user, role=admin_role)
            # Adicionar todas as permissões ao admin
            profile.permissions.set(Permission.objects.all())
            self.stdout.write(self.style.SUCCESS('✓ Usuário admin criado'))
            self.stdout.write(f'  Username: admin')
            self.stdout.write(f'  Password: admin123')
        else:
            self.stdout.write('Usuário admin já existe')

        self.stdout.write(self.style.SUCCESS('\n✓ Inicialização concluída!'))
        self.stdout.write('\nProximos passos:')
        self.stdout.write('1. Execute: python manage.py runserver')
        self.stdout.write('2. Acesse http://localhost:8000/auth/login/')
        self.stdout.write('3. Faça login com: admin / admin123')
