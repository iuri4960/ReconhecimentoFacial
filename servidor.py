
from flask import Flask, request, jsonify
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np
import json

app = Flask(__name__)

# Caminhos do projeto
BASE_DIR = Path(__file__).resolve().parent
PASTA_IMAGENS = BASE_DIR / "imagens"

ARQUIVO_MODELO = BASE_DIR / "reconhecedor.yml"
ARQUIVO_NOMES = BASE_DIR / "nomes.json"

PASTA_IMAGENS.mkdir(exist_ok=True)

# Limite de aceitação do LBPH
LIMITE = 50

# Carrega o modelo treinado
reconhecedor = cv2.face.LBPHFaceRecognizer_create()
reconhecedor.read(str(ARQUIVO_MODELO))

# Carrega os nomes das pessoas cadastradas
with open(ARQUIVO_NOMES, "r", encoding="utf-8") as arquivo:
    nomes = json.load(arquivo)

# Carrega o detector facial
detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

print("Servidor iniciado!")
print("Modelo facial carregado!")
print("Pessoas cadastradas:", nomes)


@app.route("/upload", methods=["POST"])
def receber_imagem():

    # Recebe os bytes da imagem
    dados_imagem = request.data

    if not dados_imagem:
        return jsonify({
            "autorizado": False,
            "mensagem": "Nenhuma imagem recebida"
        }), 400

    # Decodifica a imagem recebida
    imagem = cv2.imdecode(
        np.frombuffer(dados_imagem, np.uint8),
        cv2.IMREAD_COLOR
    )

    if imagem is None:
        return jsonify({
            "autorizado": False,
            "mensagem": "Imagem inválida"
        }), 400

    # Salva a imagem recebida
    nome_arquivo = datetime.now().strftime(
        "captura_%Y%m%d_%H%M%S_%f.jpg"
    )

    caminho = PASTA_IMAGENS / nome_arquivo
    cv2.imwrite(str(caminho), imagem)

    print("\nImagem recebida:", nome_arquivo)

    # Converte para escala de cinza
    cinza = cv2.cvtColor(
        imagem,
        cv2.COLOR_BGR2GRAY
    )

    # Detecta os rostos
    rostos = detector.detectMultiScale(
        cinza,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    if len(rostos) == 0:
        print("Nenhum rosto encontrado!")

        return jsonify({
            "autorizado": False,
            "mensagem": "Nenhum rosto detectado"
        }), 200

    if len(rostos) > 1:
        print("Mais de um rosto encontrado!")

        return jsonify({
            "autorizado": False,
            "mensagem": "Mais de um rosto detectado"
        }), 200

    # Extrai o rosto encontrado
    x, y, largura, altura = rostos[0]

    rosto = cinza[y:y + altura, x:x + largura]

    rosto = cv2.resize(rosto, (200, 200))

    # Realiza o reconhecimento facial
    identificador, distancia = reconhecedor.predict(rosto)

    print("Identificador:", identificador)
    print("Distância LBPH:", distancia)

    # Verifica se a pessoa está cadastrada
    if (
        distancia < LIMITE
        and str(identificador) in nomes
    ):

        nome = nomes[str(identificador)]

        print("Pessoa autorizada:", nome)

        return jsonify({
            "autorizado": True,
            "nome": nome,
            "distancia": round(float(distancia), 2),
            "mensagem": "Acesso autorizado"
        }), 200

    else:

        print("Pessoa desconhecida!")

        return jsonify({
            "autorizado": False,
            "nome": None,
            "distancia": round(float(distancia), 2),
            "mensagem": "Acesso negado"
        }), 200


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
