import io
import cv2
import numpy as np
from PIL import Image
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework import status


class LoginFacial(APIView):
    permission_classes = [AllowAny]

    def post(self, request: Request) -> Response:
        """
        Autenticación por reconocimiento facial básico (detección de rostro).
        Envía un archivo en 'imagen' (multipart/form-data).
        """
        if "imagen" not in request.FILES:
            return Response({"error": "Falta archivo 'imagen'"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            imagen_file = request.FILES["imagen"]
            img_bytes = imagen_file.read()
            pil_img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
            img_np = np.array(pil_img)
            img_gray = cv2.cvtColor(img_np, cv2.COLOR_RGB2GRAY)

            cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
            face_cascade = cv2.CascadeClassifier(cascade_path)
            faces = face_cascade.detectMultiScale(img_gray, scaleFactor=1.1, minNeighbors=5)

            authenticated = len(faces) > 0
            return Response({"authenticated": authenticated, "faces_detected": int(len(faces))}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
