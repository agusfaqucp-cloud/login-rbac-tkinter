# Sistema de Autenticación y Control de Acceso (Login + RBAC)

Proyecto en **Python + Tkinter** que implementa un sistema completo de autenticación con control de permisos basado en roles (RBAC).

## 🚀 Funcionalidades
- Inicio de sesión con validación de credenciales.
- Roles con diferentes permisos: Personal, Jefe, Gerente, Director, Supervisor, Administrador.
- Control de acceso según permisos.
- Registro de auditoría (login, bloqueos, creación de usuarios).
- Cifrado de contraseñas con **PBKDF2 + SHA256**.
- Interfaz moderna con **Tkinter**.
- Aplicación de principios **POO, SOLID y Patrones de Diseño**.

## 🧱 Estructura del Proyecto
login-rbac-tkinter/
│
├─ login_definitivo.py # Código principal
├─ data/ # Carpeta para JSON de usuarios, roles, auditoría
│ └─ (se genera automáticamente)
├─ README.md
├─ .gitignore
└─ requirements.txt
## 🖥️ Ejecución
1. Instalar Python 3.10+  
2. Ejecutar:
   ```bash
   python login_definitivo.py


---

### 🧮 `.gitignore`
Crea un archivo nuevo llamado `.gitignore` (sin extensión `.txt`) y pegá esto:

```gitignore
# Python
__pycache__/
*.pyc
*.pyo
*.pyd
*.egg-info/
build/
dist/

# Entornos virtuales
.env/
.venv/
venv/

# Archivos de sistema
.DS_Store
Thumbs.db

# Datos locales del sistema
data/users.json
data/roles.json
data/audit_log.jsonl

login-rbac-tkinter/
├─ login_definitivo.py
├─ README.md
├─ .gitignore
└─ requirements.txt
