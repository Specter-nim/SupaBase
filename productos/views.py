from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status

from core.supabase import get_supabase_client

class CatalogoProductos(APIView):
    permission_classes = [AllowAny]

    def get(self, request: Request) -> Response:
        try:
            client = get_supabase_client(service=False)
            res = client.table("productos").select("*").execute()
            return Response({"productos": res.data or []}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
