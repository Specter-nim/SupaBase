from uuid import uuid4
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status

class SimulacionPago(APIView):
    permission_classes = [AllowAny]

    def post(self, request: Request) -> Response:
        carrito = request.data.get("carrito", [])
        monto = request.data.get("monto", 0)
        metodo = request.data.get("metodo", "simulado")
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
