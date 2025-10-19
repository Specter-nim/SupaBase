from .config import supabase, create_service_client


def obtener_datos(tabla, columnas="*"):
    """Obtiene todos los registros de una tabla"""
    res = supabase.table(tabla).select(columnas).execute()
    return res.data


def insertar_dato(tabla, datos):
    """Inserta un nuevo registro en la tabla"""
    res = supabase.table(tabla).insert(datos).execute()
    return res.data


def actualizar_dato(tabla, filtros: dict, valores: dict):
    """Actualiza registros según filtros y valores dados"""
    q = supabase.table(tabla)
    for k, v in filtros.items():
        q = q.eq(k, v)
    res = q.update(valores).execute()
    return res.data


def eliminar_dato(tabla, filtros: dict):
    """Elimina registros según filtros"""
    q = supabase.table(tabla)
    for k, v in filtros.items():
        q = q.eq(k, v)
    res = q.delete().execute()
    return res.data