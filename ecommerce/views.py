from uuid import uuid4
from django.http import JsonResponse
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status

from core.supabase import get_supabase_client


class LoginEcommerce(APIView):
    permission_classes = [AllowAny]

    def post(self, request: Request) -> Response:
        username = request.data.get("username")
        password = request.data.get("password")
        if username and password:
            request.session["user"] = username
            return Response({"authenticated": True, "user": username}, status=status.HTTP_200_OK)
        return Response({"authenticated": False, "error": "Credenciales inválidas"}, status=status.HTTP_400_BAD_REQUEST)


class ProductosView(APIView):
    permission_classes = [AllowAny]

    def get(self, request: Request) -> Response:
        try:
            client = get_supabase_client(service=False)
            res = client.table("productos").select("*").execute()
            return Response({"productos": res.data or []}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PagoView(APIView):
    permission_classes = [AllowAny]

    def post(self, request: Request) -> Response:
        # Simulación de pago sin pasarela real
        carrito = request.data.get("carrito", [])
        monto = request.data.get("monto", 0)
        metodo = request.data.get("metodo", "simulado")
        if monto is None:
            monto = 0
        transaccion_id = f"sim-{uuid4()}"
        return Response(
            {
                "estado": "aprobado",
                "transaccion_id": transaccion_id,
                "monto": monto,
                "metodo": metodo,
                "items": carrito,
            },
            status=status.HTTP_200_OK,
        )
