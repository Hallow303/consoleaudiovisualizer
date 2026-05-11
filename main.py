import time
from visualizer import start, get_bars, stop
from ui import *


SELECTED_COLORS = escolher_cor()
CHAR = escolher_char()
HEIGHT = escolher_altura()


limpar_tela()
esconder_cursor()

start()

try:
    while True:
        alturas_barras = get_bars(HEIGHT)
        desenhar_barras(alturas_barras, SELECTED_COLORS, CHAR, HEIGHT)
        time.sleep(0.03)

except KeyboardInterrupt:
    stop()
    mostrar_cursor()
    print("\nPrograma encerrado com sucesso.")