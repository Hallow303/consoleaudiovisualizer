import sys
import os
import config
from config import COLORS, RAINBOW_LIST, RAINBOW_MODE


# "red": "\033[91m",
# "green": "\033[92m",
# "yellow": "\033[93m",
# "blue": "\033[94m",
# "magenta": "\033[95m",
# "cyan": "\033[96m",
# "white": "\033[97m",

def escolher_altura():
    altura = int(input("Qual é a altura maxima das barras: "))
    return altura

def escolher_char():
    char = input("Qual caractere você quer para a barra (Enter para padrão): ")

    if char == "":
        return "█"

    return char

def escolher_cor():
    print("1. vermelho\n2. Verde\n3. Amarelo\n4. Azul\n5. Roxo\n6. Ciano\n7. Branco\n8. Arco-Iris")
    e = int(input("Escolha uma cor: "))
    match e:
        case 1:
            return COLORS["red"]
        case 2:
            return COLORS["green"]
        case 3: 
            return COLORS["yellow"]
        case 4:
            return COLORS["blue"]
        case 5:
            return COLORS["magenta"]
        case 6:
            return COLORS["cyan"]
        case 7:
            return COLORS["white"]
        case 8:
            config.RAINBOW_MODE = True


def limpar_tela():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


def esconder_cursor():
    sys.stdout.write(COLORS["hide_cursor"])

def mostrar_cursor():
    sys.stdout.write(COLORS["show_cursor"])

def desenhar_barras(lista_alturas_barras, SELECTED_COLOR, CHAR, HEIGHT):
    sys.stdout.write(COLORS["home"])
    tela_renderizada = ""

    for linha_atual in range(HEIGHT, 0, -1):
        linha_renderizada = ""

        for indice_barra, altura_barra in enumerate(lista_alturas_barras):

            if RAINBOW_MODE:
                indice_cor = indice_barra % len(RAINBOW_LIST)
                cor_barra = RAINBOW_LIST[indice_cor]

            else:
                cor_barra = SELECTED_COLOR

            if altura_barra >= linha_atual:
                linha_renderizada += f" {cor_barra}{CHAR}{COLORS['reset']} "

            else:
                linha_renderizada += "   "

        tela_renderizada += linha_renderizada + "\n"

    tela_renderizada += (COLORS["white"] + "=" * (15 * 3) + COLORS["reset"] + "\n")

    sys.stdout.write(tela_renderizada)
    sys.stdout.write("Visualizer tocando... Pressione Ctrl+C para parar.")
    sys.stdout.flush()