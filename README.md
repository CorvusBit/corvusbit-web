# corvusbit-web

Sitio de Corvusbit en [corvusbit.com](https://corvusbit.com): una sola página en HTML y CSS, sin JavaScript ni build,
publicada con GitHub Pages. Presenta la empresa y SIGAEJ y sirve como sitio oficial para las tiendas de extensiones.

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
| `sitio/` | Lo que se publica, tal cual: `index.html`, `estilos.css`, `logo.svg`, `robots.txt`, `sitemap.xml` |
| `.github/workflows/sitio.yml` | Valida el HTML en cada PR y push; publica en GitHub Pages sólo desde `main` |
| `docs/guia-de-publicacion.md` | Crear el repo, activar Pages y apuntar el dominio |

Colores: tinta y papel (el cuervo) con el azul violáceo de la urraca común como acento, en claro y oscuro según el
sistema. Están como variables en `:root` de `sitio/estilos.css`.

## Documentación

[docs/guia-de-publicacion.md](docs/guia-de-publicacion.md) · [CHANGELOG.md](CHANGELOG.md)
