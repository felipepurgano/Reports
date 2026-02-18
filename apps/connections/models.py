from django.db import models
from sqlalchemy import create_engine
from urllib.parse import quote_plus
import os


class Connection(models.Model):
    """Modelo para conexões com bancos de dados."""
    DB_TYPE_CHOICES = [
        ('sqlite', 'SQLite'),
        ('mysql', 'MySQL'),
        ('postgres', 'PostgreSQL'),
        ('sqlserver', 'SQL Server'),
    ]
    
    name = models.CharField(max_length=100)
    db_type = models.CharField(max_length=20, choices=DB_TYPE_CHOICES)
    host = models.CharField(max_length=255, blank=True, null=True)
    port = models.CharField(max_length=10, blank=True, null=True)
    database = models.CharField(max_length=255)
    username = models.CharField(max_length=255, blank=True, null=True)
    password = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Conexão'
        verbose_name_plural = 'Conexões'
    
    def __str__(self):
        return self.name
    
    def get_engine(self):
        """Retorna uma engine SQLAlchemy para essa conexão."""
        if self.db_type == 'mysql':
            password = quote_plus(self.password or "")
            port = self.port or 3306
            
            # Tentar usar mysql-connector-python (driver oficial da MySQL)
            # Se não houver, cair para pymysql
            return create_engine(
                f"mysql+pymysql://{self.username}:{password}"
                f"@{self.host}:{port}/{self.database}",
                connect_args={
                    "charset": "utf8mb4"
                }
            )
        
        elif self.db_type == 'sqlite':
            # Validar que o arquivo existe
            if not os.path.exists(self.database):
                raise FileNotFoundError(f"Arquivo SQLite não encontrado: {self.database}")
            
            # Normalizar caminho para SQLite (converter backslashes para forward slashes)
            normalized_path = self.database.replace('\\', '/')
            return create_engine(f"sqlite:///{normalized_path}")
        
        elif self.db_type == 'postgres':
            password = quote_plus(self.password or "")
            port = self.port or 5432
            
            return create_engine(
                f"postgresql+psycopg2://{self.username}:{password}"
                f"@{self.host}:{port}/{self.database}"
            )
        
        elif self.db_type == 'sqlserver':
            password = quote_plus(self.password or "")
            port = self.port or 1433
            
            return create_engine(
                f"mssql+pyodbc://{self.username}:{password}"
                f"@{self.host}:{port}/{self.database}"
                "?driver=ODBC+Driver+17+for+SQL+Server"
            )
        
        else:
            raise ValueError("Tipo de banco de dados não suportado")
