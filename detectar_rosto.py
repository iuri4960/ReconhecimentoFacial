
import cv2
import glob
import os

# Localiza as imagens recebidas pelo servidor
imagens = glob.glob("imagens/*.jpg")

if not imagens:
    print("Nenhuma imagem encontrada!")
    exit()

# Seleciona a imagem mais recente
caminho = max(imagens, key=os.path.getmtime)

print("Analisando:", caminho)

# Carrega a imagem
imagem = cv2.imread(caminho)

# Converte para escala de cinza
cinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

# Carrega o classificador de rostos
classificador = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Detecta os rostos
rostos = classificador.detectMultiScale(
    cinza,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30, 30)
)

# Desenha um retângulo em cada rosto encontrado
for (x, y, largura, altura) in rostos:
    cv2.rectangle(
        imagem,
        (x, y),
        (x + largura, y + altura),
        (0, 255, 0),
        2
    )

# Exibe o resultado
print("Quantidade de rostos encontrados:", len(rostos))

cv2.imshow("Deteccao facial", imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()
