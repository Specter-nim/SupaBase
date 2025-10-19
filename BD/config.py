import os
from dotenv import load_dotenv
from supabase import create_client
import psycopg2

# Cargar las variables desde el archivo .env en la carpeta BD
dotenv_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=dotenv_path)

# Conexión con Supabase (cliente principal)
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_ANON_KEY = os.getenv("SUPABASE_ANON_KEY")
SUPABASE_SERVICE_ROLE_KEY = os.getenv("SUPABASE_SERVICE_ROLE_KEY")

# Cliente estándar (con anon key)
supabase = create_client(SUPABASE_URL, SUPABASE_ANON_KEY)

# Cliente administrativo (con service role key)
def create_service_client():
    """Crea un cliente Supabase con permisos de administrador"""
    return create_client(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY)

# Conexión directa a PostgreSQL
def conexion_postgres():
    try:
        conn = psycopg2.connect(
            dbname=os.getenv("SUPABASE_DB_NAME"),
            user=os.getenv("SUPABASE_DB_USER"),
            password=os.getenv("SUPABASE_DB_PASSWORD"),
            host=os.getenv("SUPABASE_DB_HOST"),
            port=os.getenv("SUPABASE_DB_PORT")
        )
        print("✅ Conexión a PostgreSQL exitosa")
        return conn
    except Exception as e:
        print(f"❌ Error de conexión a PostgreSQL: {e}")
        return None