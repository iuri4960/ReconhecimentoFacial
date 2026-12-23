
import cv2

print("Versão do OpenCV:", cv2.__version__)

if hasattr(cv2, "face"):
    print("Módulo cv2.face encontrado!")

    if hasattr(cv2.face, "LBPHFaceRecognizer_create"):
        print("LBPH disponível!")
    else:
        print("LBPH não encontrado!")
else:
    print("Módulo cv2.face não encontrado!")
