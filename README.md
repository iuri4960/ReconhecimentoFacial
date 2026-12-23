# Reconhecimento Facial com OpenCV e Flask

Sistema de controle de acesso por reconhecimento facial. A webcam captura uma foto, envia para um servidor Flask, e o servidor responde se a pessoa está autorizada.

## Como funciona

1. `webcam.py` captura a imagem e a envia ao servidor.
2. `servidor.py` salva a foto na pasta `imagens/` e detecta o rosto com **Haar Cascade**.
3. O rosto é comparado com o modelo **LBPH**, treinado com as fotos das pessoas autorizadas.
4. O servidor responde em JSON se o acesso foi autorizado ou negado.

## Estrutura do projeto

```
.
├── detectar_rosto.py          # Detecta rostos na imagem mais recente
├── reconhecer_rosto.py        # Reconhece o rosto na imagem mais recente
├── servidor.py                # API Flask que recebe e analisa as fotos
├── treinar_reconhecedor.py    # Treina o modelo com as pessoas autorizadas
├── verificar_lbph.py          # Verifica se o LBPH está disponível
├── webcam.py                  # Captura fotos e envia ao servidor
├── imagens/                   # Fotos recebidas pelo servidor
├── pessoas_autorizadas/       # Fotos de quem pode passar
│   ├── Maria/
│   │   ├── foto1.jpg
│   │   └── foto2.jpg
│   └── Joao/
│       ├── foto1.jpg
│       └── foto2.jpg
├── reconhecedor.yml           # Gerado pelo treinamento
└── nomes.json                 # Gerado pelo treinamento
```

## Pré-requisitos

- Python 3
- Webcam

## Instalação

```bash
git clone https://github.com/iuri4960/ReconhecimentoFacial.git
cd SEU_REPOSITORIO
pip install opencv-contrib-python numpy flask requests
```

> O reconhecedor LBPH faz parte do pacote `opencv-contrib-python`. Se o `opencv-python` já estiver instalado, desinstale-o antes para evitar conflito.

Para conferir a instalação:

```bash
python verificar_lbph.py
```

## Configuração das pastas

Na raiz do projeto, crie as duas pastas:

```bash
mkdir imagens
mkdir pessoas_autorizadas
```

### `imagens/`

Recebe as fotos tiradas pela webcam. Comece com ela vazia. O `servidor.py` também a cria automaticamente, caso não exista.

### `pessoas_autorizadas/`

Contém as fotos das pessoas que podem passar. Crie **uma subpasta para cada pessoa**. O nome da subpasta é o nome que o sistema vai exibir.

Dicas para as fotos:

- Use várias fotos de cada pessoa, com pequenas variações de expressão, ângulo e iluminação.
- O rosto deve estar visível e, de preferência, de frente.
- Use fotos com apenas uma pessoa. No treinamento, só o maior rosto de cada foto é usado.
- Evite acentos nos nomes de pastas e arquivos, pois o OpenCV pode não conseguir abri-los no Windows.

## Como usar

Execute os comandos a partir da raiz do projeto.

### 1. Treinar o reconhecedor

```bash
python treinar_reconhecedor.py
```

Isso gera os arquivos `reconhecedor.yml` e `nomes.json`. Treine novamente sempre que adicionar ou remover pessoas ou fotos.

### 2. Iniciar o servidor

```bash
python servidor.py
```

O servidor fica disponível na porta `5000`. Se você treinar o modelo novamente, reinicie o servidor.

### 3. Capturar e enviar uma foto

Em outro terminal:

```bash
python webcam.py
```

- **ESPAÇO**: captura e envia a imagem
- **ESC**: encerra o programa

### Scripts de teste (opcionais)

Analisam a foto `.jpg` mais recente da pasta `imagens/` e mostram o resultado em uma janela:

```bash
python detectar_rosto.py
python reconhecer_rosto.py
```

## API

### `POST /upload`

Recebe os bytes de uma imagem no corpo da requisição (`Content-Type: image/jpeg`).

Exemplo de resposta para uma pessoa autorizada:

```json
{
  "autorizado": true,
  "nome": "Maria",
  "distancia": 38.52,
  "mensagem": "Acesso autorizado"
}
```

O acesso não é autorizado quando a pessoa é desconhecida, quando nenhum rosto é detectado ou quando há mais de um rosto. Uma imagem vazia ou inválida retorna status `400`.

## Ajuste de precisão

A variável `LIMITE` (padrão `50`), em `servidor.py` e `reconhecer_rosto.py`, define a distância máxima para aceitar um rosto. Quanto **menor** a distância, mais parecido é o rosto.

- Diminuir o limite deixa o sistema mais rigoroso.
- Aumentar o limite deixa o sistema mais permissivo, com maior risco de aceitar a pessoa errada.

## Limitações

Este é um projeto para estudo e não deve ser usado como única proteção de um local.

- Não há detecção de vivacidade: uma foto impressa ou na tela de um celular pode enganar o sistema.
- A API não tem autenticação e aceita conexões de qualquer dispositivo da rede.
- A precisão do LBPH varia bastante com a iluminação e o ângulo do rosto.

## Privacidade

Fotos de rostos são dados pessoais sensíveis. Não as envie para o GitHub.

```
imagens/
pessoas_autorizadas/
reconhecedor.yml
nomes.json
```
