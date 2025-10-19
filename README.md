# Proyecto Django + Supabase (BCRP)

Este proyecto centraliza la conexión a Supabase y expone endpoints REST sin vistas ni archivos estáticos. Se validaron los endpoints tras reiniciar el servidor, confirmando funcionamiento básico y la conexión con Supabase.

## Requisitos
- Python 3.11+ (recomendado)
- Entorno virtual (carpeta `.venv` incluida)
- Dependencias: `pip install -r requirements.txt`
- Credenciales de Supabase en `.env` (raíz) o `BD/.env` (módulo BD)

## Configuración de entorno
El proyecto puede cargar variables de entorno desde dos ubicaciones:
- `core/supabase.py` lee `BASE_DIR/.env`.
- `BD/config.py` lee `BD/.env`.

Variables mínimas:
```
SUPABASE_URL=<https://xxx.supabase.co>
SUPABASE_ANON_KEY=<clave_anon>
# Opcional (admin)
SUPABASE_SERVICE_ROLE_KEY=<clave_service_role>
# Alternativa si no usas ANON
SUPABASE_KEY=<otra_clave_publica>
```

Variables opcionales para conexión directa a Postgres (si usas `BD/config.py.conexion_postgres()`):
```
SUPABASE_DB_NAME=<nombre_db>
SUPABASE_DB_USER=<usuario>
SUPABASE_DB_PASSWORD=<password>
SUPABASE_DB_HOST=<host>
SUPABASE_DB_PORT=5432
```

## Ejecutar el servidor
```
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

## Endpoints validados (sin vistas/estáticos)
- `GET /productos/` — Lista productos vía Supabase
  - Ejemplo PowerShell:
    ```powershell
    curl.exe -s http://127.0.0.1:8000/productos/
    ```
- `POST /login_ecomerce/login/` — Login simple (session)
  - Ejemplo PowerShell:
    ```powershell
    $body = '{"username":"test","password":"123"}';
    Invoke-RestMethod -Uri http://127.0.0.1:8000/login_ecomerce/login/ -Method Post -ContentType 'application/json' -Body $body
    ```
- `POST /pago/` — Simulación de pago
  - Ejemplo PowerShell:
    ```powershell
    $body = '{"carrito":[{"id":1,"qty":2}],"monto":150.5,"metodo":"tarjeta"}';
    Invoke-RestMethod -Uri http://127.0.0.1:8000/pago/ -Method Post -ContentType 'application/json' -Body $body
    ```
- `GET /fraude/detectar/` — Detección de fraude (opcional consulta Supabase)
  - Ejemplo:
    ```powershell
    curl.exe -s http://127.0.0.1:8000/fraude/detectar/
    ```

Otros endpoints disponibles:
- `GET /ecommerce/productos/`, `POST /ecommerce/login/`, `POST /ecommerce/pago/`
- `POST /datos/limpiar/` — requiere `SUPABASE_SERVICE_ROLE_KEY` y políticas RLS adecuadas

## Resultado de la validación
- `GET /productos/` — HTTP 200, datos devueltos desde Supabase.
- `POST /login_ecomerce/login/` — HTTP 200, autenticación simulada.
- `POST /pago/` — HTTP 200, transacción simulada.
- `GET /fraude/detectar/` — HTTP 200, sin sospechosas si la tabla está vacía.

## Conexión con Supabase
La conexión se realiza con `core/supabase.get_supabase_client()`:
- Usa `SUPABASE_URL` y una de las claves: `SUPABASE_ANON_KEY` (preferida), `SUPABASE_KEY` (fallback), o `SUPABASE_SERVICE_ROLE_KEY` (modo admin).
- Si faltan variables, se lanzará un error. Asegúrate de incluir al menos `SUPABASE_URL` y una clave válida.

### Errores comunes y cómo corregir
- `Faltan variables de entorno: SUPABASE_URL y/o claves (ANON/SERVICE/KEY)`
  - Verifica el archivo `.env` en la raíz o `BD/.env` y que se cargue correctamente.
- `RLS denegado` o `403` al operar tablas
  - Revisa las políticas de Row Level Security en Supabase.
  - Usa `SUPABASE_SERVICE_ROLE_KEY` solo en endpoints administrativos.
- `Tabla inexistente` (ej. `productos`, `transacciones`)
  - Crea las tablas en Supabase y ajusta columnas como en los ejemplos del proyecto.
- `Conexión Postgres falla` usando `BD/config.py`
  - Verifica host, puerto, usuario y password.
  - Asegúrate de permitir acceso a tu IP desde Supabase (si aplica).

## Estructura clave
- `core/` — Configuración Django, urls y cliente Supabase central (`supabase.py`).
- `BD/` — Configuración alternativa (`BD/.env`, `BD/config.py`, `BD/operaciones.py`) y funciones CRUD reutilizables.
- `apps/` — `ecommerce`, `productos`, `pago`, `fraude`, `login_ecomerce`, `login_facial`, `datos`.

## Versionado de secretos
`.gitignore` excluye `BD/.env` y `.env` para evitar subir credenciales.

## Publicación en GitHub
Se preparó el commit: "Implementación de Conexión con Supabase".
Si el push requiere autenticación, configura tus credenciales:
```powershell
# Inicializa y agrega remoto (si aún no existe)
git init
git branch -M main
git remote add origin https://github.com/Specter-nim/SupaBase.git

# Commit y push
git add .
git commit -m "Implementación de Conexión con Supabase"
# Autenticación:
# 1) Configura un PAT (token) y usa el helper de credenciales
# 2) O usa SSH si ya tienes claves:
#    git remote set-url origin git@github.com:Specter-nim/SupaBase.git
# Finalmente
git push -u origin main
```

## Notas finales
- No se incluyeron vistas HTML ni archivos estáticos en la validación.
- Para producción, no expongas `SUPABASE_SERVICE_ROLE_KEY` en endpoints públicos. Limítalo a procesos administrativos y aplica RLS.