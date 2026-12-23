
import cv2
import json
import glob
import os

# Carrega o reconhecedor treinado
reconhecedor = cv2.face.LBPHFaceRecognizer_create()
reconhecedor.read("reconhecedor.yml")

# Carrega os nomes cadastrados
with open("nomes.json", "r", encoding="utf-8") as arquivo:
    nomes = json.load(arquivo)

# Detector de rostos
detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Seleciona a imagem mais recente
imagens = glob.glob("imagens/*.jpg")

if not imagens:
    print("Nenhuma imagem encontrada!")
    exit()

caminho = max(imagens, key=os.path.getmtime)

imagem = cv2.imread(caminho)
cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

# Detecta os rostos
rostos = detector.detectMultiScale(
    cinza,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30, 30)
)

if len(rostos) == 0:
    print("Nenhum rosto encontrado!")

for (x, y, largura, altura) in rostos:

    rosto = cinza[y:y + altura, x:x + largura]
    rosto = cv2.resize(rosto, (200, 200))

    # Realiza o reconhecimento
    identificador, confianca = reconhecedor.predict(rosto)
    print("Identificador:", identificador)
    print("Distância:", confianca)

    # Define o limite de aceitação
    LIMITE = 50

    if confianca < LIMITE and str(identificador) in nomes:

        nome = nomes[str(identificador)]
        texto = f"Autorizado: {nome}"
        cor = (0, 255, 0)

        print(f"Pessoa reconhecida: {nome}")
        print(f"Distância LBPH: {confianca:.2f}")

    else:

        texto = "Desconhecido"
        cor = (0, 0, 255)

        print("Pessoa não cadastrada!")
        print(f"Distância LBPH: {confianca:.2f}")

    # Desenha o resultado
    cv2.rectangle(
        imagem,
        (x, y),
        (x + largura, y + altura),
        cor,
        2
    )

    cv2.putText(
        imagem,
        texto,
        (x, y - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        cor,
        2
    )

cv2.imshow("Reconhecimento facial", imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()
