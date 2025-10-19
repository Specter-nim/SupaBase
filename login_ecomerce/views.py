from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status

class LoginEcommerceSimple(APIView):
    permission_classes = [AllowAny]

    def post(self, request: Request) -> Response:
        username = request.data.get("username")
        password = request.data.get("password")
        if username and password:
            request.session["user"] = username
            return Response({"authenticated": True, "user": username}, status=status.HTTP_200_OK)
        return Response({"authenticated": False, "error": "Credenciales inválidas"}, status=status.HTTP_400_BAD_REQUEST)
