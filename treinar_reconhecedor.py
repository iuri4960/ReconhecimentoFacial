
import cv2
import os

PASTA_PESSOAS = "pessoas_autorizadas"

# Detector de rostos
detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Reconhecedor LBPH
reconhecedor = cv2.face.LBPHFaceRecognizer_create()

rostos = []
identificadores = []

nomes_pessoas = {}

# Percorre as pastas das pessoas cadastradas
for identificador, nome in enumerate(os.listdir(PASTA_PESSOAS)):

    caminho_pessoa = os.path.join(PASTA_PESSOAS, nome)

    if not os.path.isdir(caminho_pessoa):
        continue

    nomes_pessoas[identificador] = nome

    print("Analisando pessoa:", nome)

    for arquivo in os.listdir(caminho_pessoa):

        caminho_imagem = os.path.join(caminho_pessoa, arquivo)

        imagem = cv2.imread(caminho_imagem)

        if imagem is None:
            print("Não foi possível carregar:", arquivo)
            continue

        cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

        deteccoes = detector.detectMultiScale(
            cinza,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )

        if len(deteccoes) == 0:
            print("Nenhum rosto encontrado:", arquivo)
            continue

        # Utiliza o maior rosto encontrado
        x, y, largura, altura = max(
            deteccoes,
            key=lambda r: r[2] * r[3]
        )

        rosto = cinza[y:y + altura, x:x + largura]

        rosto = cv2.resize(rosto, (200, 200))

        rostos.append(rosto)
        identificadores.append(identificador)

if len(rostos) == 0:
    print("Nenhum rosto válido encontrado!")
    exit()

# Treina o reconhecedor
reconhecedor.train(rostos, __import__("numpy").array(identificadores))

# Salva o treinamento
reconhecedor.write("reconhecedor.yml")

# Salva a associação entre números e nomes
import json

with open("nomes.json", "w", encoding="utf-8") as arquivo:
    json.dump(nomes_pessoas, arquivo, ensure_ascii=False, indent=4)

print("\nTreinamento concluído!")
print("Total de imagens utilizadas:", len(rostos))
print("Pessoas cadastradas:", nomes_pessoas)
