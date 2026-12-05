"""Genera el pixel art del sitio a partir de dibujos en texto: el nombre "corvusbit", los íconos de los
servicios y la imagen que muestran las redes al compartir el enlace.

Uso (desde la raíz del repo):  python herramientas/pixel_art.py
Requiere Pillow (pip install pillow) sólo para la imagen de redes.

Para cambiar un ícono, editá su dibujo: "#" es un píxel pintado y "." uno vacío. Las letras son las mismas
del logo horizontal de Google Workspace, así el nombre se ve igual en todos lados.
"""
from pathlib import Path

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent.parent
IMAGENES = RAIZ / "sitio" / "img"

# El nombre va siempre sobre fondo oscuro (encabezado y pie), así que los colores son fijos.
COLOR_CORVUS = "#ece6f5"
COLOR_BIT = "#a48be0"
COLOR_ICONO = "#e9e1ff"

# Minúsculas de 7 filas: las dos primeras son para las astas de b, i y t.
LETRAS = {
    "b": ["#....", "#....", "####.", "#...#", "#...#", "#...#", "####."],
    "c": [".....", ".....", ".###.", "#....", "#....", "#....", ".###."],
    "i": [".#.", "...", "##.", ".#.", ".#.", ".#.", "###"],
    "o": [".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."],
    "r": [".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."],
    "s": [".....", ".....", ".####", "#....", ".###.", "....#", "####."],
    "t": [".#..", ".#..", "####", ".#..", ".#..", ".#..", "..##"],
    "u": [".....", ".....", "#...#", "#...#", "#...#", "#..##", ".##.#"],
    "v": [".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
}

ICONOS = {
    "web": [
        "............",
        "############",
        "#.#.#......#",
        "############",
        "#..........#",
        "#.###.####.#",
        "#.###.####.#",
        "#.###......#",
        "#.###.###..#",
        "#..........#",
        "############",
        "............",
    ],
    "escritorio": [
        "............",
        "############",
        "#..........#",
        "#.##.......#",
        "#.##.####..#",
        "#..........#",
        "#.######...#",
        "#..........#",
        "############",
        ".....##.....",
        "...######...",
        "............",
    ],
    "integraciones": [
        "............",
        ".......#....",
        ".......##...",
        ".##########.",
        ".......##...",
        ".......#....",
        "....#.......",
        "...##.......",
        ".##########.",
        "...##.......",
        "....#.......",
        "............",
    ],
    "extensiones": [
        "....##......",
        "...####.....",
        ".########...",
        ".########...",
        ".##########.",
        ".##########.",
        ".########...",
        ".########...",
        ".########...",
        ".########...",
        "............",
        "............",
    ],
    "modernizacion": [
        "............",
        "...#####....",
        "..#.....#.#.",
        ".#.......##.",
        ".#......###.",
        ".#..........",
        "..........#.",
        ".###......#.",
        ".##.......#.",
        ".#.#.....#..",
        "....#####...",
        "............",
    ],
    "soporte": [
        "............",
        ".##########.",
        ".#........#.",
        ".#......#.#.",
        ".#.....##.#.",
        ".#.#..##..#.",
        ".#.####...#.",
        ".#..##....#.",
        "..#......#..",
        "...#....#...",
        "....####....",
        "............",
    ],
}


def trazado(dibujo, desplazamiento_x=0):
    """Convierte un dibujo en texto al atributo d de un <path>: un rectángulo por cada tramo de "#" de una fila."""
    partes = []
    for y, fila in enumerate(dibujo):
        x = 0
        while x < len(fila):
            if fila[x] != "#":
                x += 1
                continue
            inicio = x
            while x < len(fila) and fila[x] == "#":
                x += 1
            ancho = x - inicio
            partes.append(f"M{inicio + desplazamiento_x} {y}h{ancho}v1h-{ancho}z")
    return "".join(partes)


def svg(ancho, alto, caminos, etiqueta=None):
    accesibilidad = f' role="img" aria-label="{etiqueta}"' if etiqueta else ' aria-hidden="true"'
    cuerpo = "".join(f'<path fill="{color}" d="{d}"/>' for color, d in caminos)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" '
            f'shape-rendering="crispEdges"{accesibilidad}>{cuerpo}</svg>\n')


def generar_nombre():
    """"corvus" y "bit" en dos colores, con una columna vacía entre letras."""
    caminos = []
    x = 0
    for texto, color in (("corvus", COLOR_CORVUS), ("bit", COLOR_BIT)):
        d = ""
        for letra in texto:
            dibujo = LETRAS[letra]
            d += trazado(dibujo, x)
            x += len(dibujo[0]) + 1
        caminos.append((color, d))
    ancho = x - 1
    (IMAGENES / "corvusbit.svg").write_text(svg(ancho, 7, caminos, "Corvusbit"), encoding="utf-8")
    return ancho


def generar_iconos():
    carpeta = IMAGENES / "iconos"
    carpeta.mkdir(exist_ok=True)
    for nombre, dibujo in ICONOS.items():
        contenido = svg(len(dibujo[0]), len(dibujo), [(COLOR_ICONO, trazado(dibujo))])
        (carpeta / f"{nombre}.svg").write_text(contenido, encoding="utf-8")


def pintar(lienzo, dibujo, x0, y0, escala, color):
    rgba = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
    for y, fila in enumerate(dibujo):
        for x, celda in enumerate(fila):
            if celda == "#":
                bloque = Image.new("RGBA", (escala, escala), rgba)
                lienzo.alpha_composite(bloque, (x0 + x * escala, y0 + y * escala))


def generar_imagen_para_redes():
    """1200x630, la medida que piden LinkedIn, WhatsApp y X: el cuervo a la izquierda y el nombre al lado."""
    ancho, alto = 1200, 630
    lienzo = Image.new("RGBA", (ancho, alto), "#0e0b16")
    # Degradé radial suave detrás del cuervo, en los tonos de la niebla del avatar.
    centro_x, centro_y, radio = 330, 315, 520
    pincel = ImageDraw.Draw(lienzo)
    for paso in range(radio, 0, -8):
        tono = 1 - paso / radio
        color = (int(14 + 40 * tono), int(11 + 30 * tono), int(22 + 52 * tono), 255)
        pincel.ellipse((centro_x - paso, centro_y - paso, centro_x + paso, centro_y + paso), fill=color)

    cuervo = Image.open(IMAGENES / "cuervo.png").convert("RGBA")
    escala_cuervo = 5
    cuervo = cuervo.resize((cuervo.width * escala_cuervo, cuervo.height * escala_cuervo), Image.Resampling.NEAREST)
    lienzo.alpha_composite(cuervo, (centro_x - cuervo.width // 2, centro_y - cuervo.height // 2))

    escala_texto = 10
    x = 640
    y = (alto - 7 * escala_texto) // 2
    for texto, color in (("corvus", COLOR_CORVUS), ("bit", COLOR_BIT)):
        for letra in texto:
            dibujo = LETRAS[letra]
            pintar(lienzo, dibujo, x, y, escala_texto, color)
            x += (len(dibujo[0]) + 1) * escala_texto

    lienzo.convert("RGB").save(IMAGENES / "redes.png", optimize=True)


if __name__ == "__main__":
    generar_nombre()
    generar_iconos()
    generar_imagen_para_redes()
    print(f"Listo: {IMAGENES}")
