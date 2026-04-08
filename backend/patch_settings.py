import os, re

base_dir = os.path.dirname(os.path.abspath(__file__))
settings_path = os.path.join(base_dir, 'esports', 'settings.py')

with open(settings_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Make imports aware of dotenv
imports = """
import os
from dotenv import load_dotenv

load_dotenv()
"""
if "from dotenv" not in content:
    content = content.replace("from pathlib import Path", "from pathlib import Path\n" + imports)

# Add installed apps
apps = """
    'rest_framework',
    'corsheaders',
    'coreapi',
    'api',
]
"""
content = re.sub(r'\]\n*', apps, content, count=1, flags=re.M) if "rest_framework" not in content else content

# Middleware
middleware = """
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
"""
content = re.sub(r"MIDDLEWARE = \[", "MIDDLEWARE = [\n" + middleware, content) if "CorsMiddleware" not in content else content

# CORS and REST framework settings
append_settings = """

CORS_ALLOW_ALL_ORIGINS = True

REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'rest_framework.schemas.coreapi.AutoSchema'
}
"""
if "CORS_ALLOW_ALL_ORIGINS" not in content:
    content += append_settings

# Database configuration
db_config = """DATABASES = {
    'default': {
        'ENGINE': 'mssql',
        'NAME': os.environ.get('DB_NAME', 'ESportsDB'),
        'USER': os.environ.get('DB_USER', 'sa'),
        'PASSWORD': os.environ.get('DB_PASSWORD', 'YourStrong!Passw0rd'),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', '1433'),
        'OPTIONS': {
            'driver': 'ODBC Driver 17 for SQL Server',
            'encrypt': 'no',
        },
    }
}"""
content = re.sub(r"DATABASES = \{.*?^\}", db_config, content, flags=re.MULTILINE|re.DOTALL)

with open(settings_path, 'w', encoding='utf-8') as f:
    f.write(content)
