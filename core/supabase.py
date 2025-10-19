from typing import Optional
import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()


def get_supabase_client(service: bool = False) -> Client:
    """
    Devuelve un cliente de Supabase.
    - Si service=True usa `SUPABASE_SERVICE_ROLE_KEY`.
    - Si service=False usa `SUPABASE_ANON_KEY`; si no existe, usa `SUPABASE_KEY`.
    Requiere `SUPABASE_URL` y la clave correspondiente en el entorno (.env).
    """
    url = os.environ.get("SUPABASE_URL")
    key = (
        os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
        if service
        else (os.environ.get("SUPABASE_ANON_KEY") or os.environ.get("SUPABASE_KEY"))
    )
    if not url or not key:
        raise RuntimeError(
            "Faltan variables de entorno: SUPABASE_URL y/o claves (ANON/SERVICE/KEY)"
        )
    return create_client(url, key)