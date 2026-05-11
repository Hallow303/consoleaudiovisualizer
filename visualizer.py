import numpy as np
import sounddevice as sd

buffer_audio = np.zeros(1024)


def callback(dados_entrada_audio, quantidade_frames, tempo_callback, status_stream):

    global buffer_audio
    buffer_audio = dados_entrada_audio[:, 0]

stream_entrada_audio = sd.InputStream(callback=callback, channels=1)

def get_bars(HEIGHT):

    espectro_frequencia = np.abs(np.fft.rfft(buffer_audio))
    blocos_frequencia = np.array_split(espectro_frequencia, 15)

    lista_alturas_barras = []

    for bloco_frequencia in blocos_frequencia:

        volume_medio_bloco = np.mean(bloco_frequencia)
        altura_barra = int(min(volume_medio_bloco * 80, HEIGHT)) # 80 é a sensibilidade, quanto menor for, menor seram as barras sksksk
        lista_alturas_barras.append(altura_barra)

    return lista_alturas_barras

def start():
    stream_entrada_audio.start()

def stop():
    stream_entrada_audio.stop()