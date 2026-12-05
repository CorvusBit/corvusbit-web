# corvusbit-web

Sitio de Corvusbit en [corvusbit.com](https://corvusbit.com): una sola página en HTML y CSS, sin JavaScript ni build,
publicada con GitHub Pages. Presenta el estudio (servicios, proyectos vigentes, cómo trabajamos, preguntas frecuentes
sobre contratación y contacto) y sirve como sitio oficial para las tiendas de extensiones.

## Cómo correrlo

```bash
npm install          # sólo instala el validador de HTML
npm run local        # http://127.0.0.1:4321 (usa Python; también sirve abrir sitio/index.html)
npm run validar      # el mismo chequeo que corre el CI
```

Requisitos: Node 22.22 o más nuevo (para el validador) y Python 3 para el servidor local.

## Estructura

| Ruta | Qué es |
|---|---|
| `sitio/` | Lo que se publica, tal cual: `index.html`, `estilos.css`, `robots.txt`, `sitemap.xml` |
| `sitio/img/` | Pixel art de la marca: el cuervo sin fondo (`cuervo.png`), el ícono de la pestaña (`icono*.png`), el nombre (`corvusbit.svg`), los íconos de servicios (`iconos/`) y la imagen para redes (`redes.png`) |
| `sitio/privacidad/` | Políticas de privacidad que piden las tiendas de extensiones |
| `herramientas/pixel_art.py` | Genera `corvusbit.svg`, `iconos/` y `redes.png` a partir de dibujos en texto |
| `.github/workflows/sitio.yml` | Valida el HTML en cada PR y push; publica en GitHub Pages sólo desde `main` |
| `docs/guia-de-publicacion.md` | Crear el repo, activar Pages y apuntar el dominio |

## Diseño

- **Colores**: los violetas del cuervo, declarados una sola vez en `:root` de `sitio/estilos.css` con `light-dark()`.
  Las secciones con clase `noche` (encabezado, portada, proyectos, contacto y pie) son siempre oscuras; el resto sigue
  el tema claro u oscuro del sistema.
- **Pixel art**: `cuervo.png` es el dibujo final del logo (96x96, sin fondo) y se agranda sólo a
  escala entera con `image-rendering: pixelated`. Para cambiar un ícono o el nombre, editá su dibujo en
  `herramientas/pixel_art.py` y corré `python herramientas/pixel_art.py` (necesita `pip install pillow`).
- **Animaciones**: sólo CSS. Las que dependen del scroll (aparición de secciones, barra de avance, encabezado) usan
  `animation-timeline` dentro de `@supports`, así que donde no existe el contenido se ve fijo. Con "reducir movimiento"
  activado en el sistema no se anima nada.
- **Caché del CSS**: las páginas enlazan `estilos.css?v=dev` y, al publicar, el CI cambia `dev` por el commit. Así el
  navegador baja el CSS nuevo junto con el HTML en vez de usar el que tenía guardado. Una página nueva tiene que
  enlazar el CSS con el mismo `?v=dev`.
- **Formulario de contacto**: no hay servidor; arma un `mailto:` con el motivo como asunto y el mensaje como cuerpo, y lo
  abre el programa de correo de quien escribe. Por eso la CSP permite `form-action mailto:`.

## Documentación

[docs/guia-de-publicacion.md](docs/guia-de-publicacion.md) · [CHANGELOG.md](CHANGELOG.md)
