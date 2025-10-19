from datetime import datetime, timedelta
from collections import defaultdict
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status

from core.supabase import get_supabase_client


THRESHOLD_MONTO = 1000.0
VENTANA_MINUTOS = 5


def detectar(transacciones: list) -> list:
    sospechosas = []
    por_usuario = defaultdict(list)

    for tx in transacciones:
        # Regla 1: Monto elevado
        if float(tx.get("monto", 0) or 0) > THRESHOLD_MONTO:
            sospechosas.append({"id": tx.get("id"), "motivo": "Monto elevado"})
        # Agrupar por usuario para reglas temporales
        uid = tx.get("user_id")
        ts = tx.get("timestamp")
        if ts:
            try:
                dt = datetime.fromisoformat(ts)
            except Exception:
                # Intentar formato alternativo
                try:
                    dt = datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")
                except Exception:
                    dt = None
        else:
            dt = None
        por_usuario[uid].append(dt)

    # Regla 2: Muchas transacciones en ventana corta
    for uid, fechas in por_usuario.items():
        fechas_validas = [f for f in fechas if isinstance(f, datetime)]
        fechas_validas.sort()
        for i in range(len(fechas_validas)):
            inicio = fechas_validas[i]
            fin = inicio + timedelta(minutes=VENTANA_MINUTOS)
            conteo = sum(1 for f in fechas_validas if inicio <= f <= fin)
            if conteo >= 3:
                sospechosas.append({"user_id": uid, "motivo": f"{conteo} transacciones en {VENTANA_MINUTOS} min"})
                break

    return sospechosas


class DeteccionFraude(APIView):
    permission_classes = [AllowAny]

    def get(self, request: Request) -> Response:
        """
        Opcional: intenta leer transacciones desde Supabase (tabla 'transacciones').
        """
        try:
            client = get_supabase_client(service=False)
            res = client.table("transacciones").select("*").limit(50).execute()
            sospechosas = detectar(res.data or [])
            return Response({"sospechosas": sospechosas, "total": len(sospechosas)}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request: Request) -> Response:
        """
        Recibe JSON con lista de transacciones para evaluar.
        """
        transacciones = request.data.get("transacciones", [])
        sospechosas = detectar(transacciones)
        return Response({"sospechosas": sospechosas, "total": len(sospechosas)}, status=status.HTTP_200_OK)
