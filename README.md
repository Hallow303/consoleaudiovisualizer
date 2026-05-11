# Visualizador de Áudio no Terminal em Python

Um visualizador de áudio simples feito em Python que mostra o som do microfone em tempo real direto no terminal. O programa cria barras animadas que reagem ao áudio capturado, parecido com aqueles visualizadores de música.

<p align="center">
  <img src="assets/demo.gif" width="500">
</p>

## Features

* Visualização de áudio em tempo real no terminal.
* Barras animadas que reagem ao som do microfone.
* Código separado em módulos para ficar mais organizado.
* Configurações fáceis de editar.
* Cores e animações usando ANSI.
* Processamento de áudio usando FFT.

## Como funciona

O projeto foi separado em alguns arquivos para deixar tudo mais organizado:

* `config.py`
  Guarda as configurações do projeto, como quantidade de barras, altura, FPS, sensibilidade e cores.

* `visualizer.py`
  Responsável por capturar o áudio do microfone e transformar ele em dados que podem ser usados no visualizador.

* `ui.py`
  Cuida da parte visual no terminal, desenhando as barras e atualizando a tela.

* `main.py`
  Arquivo principal que conecta tudo e mantém o programa rodando.

## Tecnologias usadas

* Python 3
* `numpy`
* `sounddevice`
* ANSI Escape Codes

## Como usar

### 1. Clone o repositório

```bash
git clone https://github.com/Hallow303/consoleaudiovisualizer.git
cd audiovisualizer
```

### 2. Instale as dependências

```bash
pip install numpy sounddevice
```

### 3. Execute o programa

```bash
python main.py
```

### 4. Para parar

Pressione `Ctrl + C` no terminal.

