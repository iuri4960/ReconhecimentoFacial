
import cv2
import requests

# Endereco do servidor Flask
url = "http://127.0.0.1:5000/upload"

# Inicializa a webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Erro ao acessar a webcam!")
    exit()

print("Webcam iniciada!")
print("Pressione ESPACO para capturar e enviar uma imagem.")
print("Pressione ESC para sair.")

while True:

    # Captura um quadro da webcam
    sucesso, frame = camera.read()

    if not sucesso:
        print("Erro ao capturar imagem!")
        break

    # Mostra a imagem na tela
    cv2.imshow("Camera do notebook", frame)

    tecla = cv2.waitKey(1) & 0xFF

    # ESPACO captura e envia a imagem
    if tecla == 32:

        # Codifica a imagem em JPEG
        sucesso, imagem = cv2.imencode(".jpg", frame)

        if sucesso:

            # Envia a imagem ao servidor
            resposta = requests.post(
                url,
                data=imagem.tobytes(),
                headers={
                    "Content-Type": "image/jpeg"
                }
            )

            print("Resposta do servidor:")
            print(resposta.status_code)
            print(resposta.json())

    # ESC encerra o programa
    elif tecla == 27:
        break

# Libera a webcam
camera.release()
cv2.destroyAllWindows()
