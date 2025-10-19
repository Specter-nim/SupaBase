from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status

from core.supabase import get_supabase_client


class LimpiezaDatos(APIView):
    permission_classes = [AllowAny]

    def post(self, request: Request) -> Response:
        """
        Limpia registros nulos en la tabla 'productos' de Supabase.
        - Elimina filas con 'nombre' o 'precio' nulos.
        """
        try:
            client = get_supabase_client(service=True)
            # Eliminar registros con valores nulos en nombre o precio
            # Usamos filtro OR con PostgREST
            res = client.table("productos").delete().or_("nombre.is.null,precio.is.null").execute()
            return Response({"eliminados": res.count or 0}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
