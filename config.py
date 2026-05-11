CHAR = "█" # Caractere padrão usado para desenhar as barras

COLORS = {
    "reset": "\033[0m",
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "magenta": "\033[95m",
    "cyan": "\033[96m",
    "white": "\033[97m",
    "hide_cursor": "\033[?25l",
    "show_cursor": "\033[?25h",
    "home": "\033[H"
}

RAINBOW_LIST = [
    COLORS["red"],
    COLORS["yellow"],
    COLORS["green"],
    COLORS["cyan"],
    COLORS["blue"],
    COLORS["magenta"]
]

RAINBOW_MODE = False  # dar pra muda isso no menu