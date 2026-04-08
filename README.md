

# eSports Management System 

### Descripción del Proyecto
Este sistema permite gestionar equipos, juegos y plataformas de eSports. Incluye una **API REST** robusta desarrollada con Django y un **Frontend** dinámico para visualizar la información en tiempo real.

### Stack Tecnológico 🛠️
* **Backend:** Python 3.12+, Django 5.1+, Django Rest Framework.
* **Base de Datos:** SQL Server (MSSQL).
* **Frontend:** HTML5, CSS3, JavaScript (Vanilla).
* **Gestor de paquetes:** UV (o Pip).

---

###  Prerrequisitos
* Python 3.12 o superior.
* SQL Server (instancia local o remota).
* ODBC Driver para SQL Server (necesario para la conexión).

---

###  Configuración del Entorno (`.env`)
Crea un archivo llamado `.env` en la carpeta `backend/` basado en `.env.example`:

```env
DB_NAME=ESportsDB
DB_USER=sa
DB_PASSWORD=tu_contraseña_aquí
DB_HOST=127.0.0.1
DB_PORT=1433
```

---

###  Instalación y Configuración

#### Opción A: Usando UV (Recomendado)
```bash
cd backend
uv venv
source .venv/Scripts/activate  # En Windows
uv pip install -r requirements.txt
```

#### Opción B: Usando PIP (Alternativo)
```bash
cd backend
python -m venv .venv
source .venv/Scripts/activate  # En Windows
pip install -r requirements.txt
```

---

###  Base de Datos y Servidor
Una vez instalado, ejecuta estos comandos dentro de la carpeta `backend/` para preparar el sistema:

1.  **Migraciones:** Crea las tablas en SQL Server.
    ```bash
    python manage.py makemigrations api
    python manage.py migrate
    ```
2.  **Superusuario:** Crea una cuenta para el panel de administración.
    ```bash
    python manage.py createsuperuser
    ```
3.  **Ejecución:** Inicia la API.
    ```bash
    python manage.py runserver
    ```

---

###  Acceso al Sistema

* **API REST:** [http://127.0.0.1:8000/api/](http://127.0.0.1:8000/api/)
* **Documentación Interactiva:** [http://127.0.0.1:8000/docs/](http://127.0.0.1:8000/docs/)
* **Panel de Administración:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) (Usa las credenciales del superusuario).

---

###  Ejecución del Front-end
1.  Asegúrate de que el backend esté corriendo en el puerto 8000.
2.  Navega a la carpeta `frontend/`.
3.  Abre el archivo `index.html` en cualquier navegador (Chrome, Edge, etc.) o usa la extensión **Live Server** de VS Code para una mejor experiencia.

---

###  Tips extra
* Los datos iniciales pueden ser cargados ejecutando `python main.py` en la carpeta backend después de las migraciones.
* Para gestionar (crear/editar/borrar) datos, se recomienda usar el **Panel de Administración** integrado.

---
