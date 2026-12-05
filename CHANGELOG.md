# Changelog

Formato [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/); versionado
[SemVer](https://semver.org/lang/es/).

## [Sin publicar]

### Agregado

- Página inicial de corvusbit.com: qué es Corvusbit, los módulos de SIGAEJ (en desarrollo), cómo se cuidan los datos
  y contacto (ventas@corvusbit.com).
- Logo provisorio en SVG (un cuervo con un "bit" por ojo), también como ícono de la pestaña.
- Tema claro y oscuro según el sistema, diseño para celular primero, sin JavaScript y con una política de seguridad
  (CSP) que sólo permite recursos propios.
- Datos estructurados de la organización (schema.org), `robots.txt` y `sitemap.xml`.
- CI: validación del HTML con `html-validate` y publicación en GitHub Pages desde `main`.
- Política de privacidad de la extensión «SIGAEJ - Agente del PJN» en `/privacidad/agente-pjn/`, que piden la Chrome
  Web Store y Edge Add-ons. Está en el `sitemap.xml` pero no se enlaza desde la página inicial. Contacto:
  privacidad@corvusbit.com.
- Secciones nuevas en la página inicial: servicios, proyectos vigentes (SIGAEJ, en desarrollo), cómo trabajamos,
  nosotros, preguntas frecuentes sobre contratación (desplegables con `details`) y contacto con ventas@corvusbit.com y
  un formulario que prepara el correo.
- Cinta de tecnologías, ventana animada de muestra de SIGAEJ y animaciones sólo con CSS: entrada de la portada,
  aparición de secciones y barra de avance atadas al scroll (con `@supports`) y nada de movimiento con "reducir
  movimiento".
- Aviso legal en `/legal/`, enlazado desde el pie: condiciones del sitio, seguridad de la información, datos personales
  (Ley 25.326, con la leyenda de la AAIP), propiedad intelectual, marcas de terceros y normas aplicables.
- Imagen para redes de 1200x630 (`og:image`) y `herramientas/pixel_art.py`, que genera el nombre, los íconos y esa
  imagen a partir de dibujos en texto.

### Cambiado

- Rediseño completo con la paleta violeta del logo: secciones siempre oscuras (portada, proyectos, contacto, pie) y el
  resto en claro u oscuro según el sistema. La página se presenta como estudio de desarrollo a medida, no sólo como
  SIGAEJ.
- El logo provisorio en SVG se reemplaza por el cuervo en pixel art y el nombre «corvusbit» con la misma letra del logo
  de Google Workspace; el ícono de la pestaña es el avatar con niebla.
- La política de privacidad usa el encabezado y el pie nuevos.
- Los servicios se describen por el tipo de solución, sin nombrar tecnologías. El pie sólo muestra ventas@corvusbit.com
  como contacto y no lleva el símbolo ©.
- «¿Por qué un cuervo?» muestra el cuervo sin fondo, con un halo violeta, en lugar de la escena del bosque.

### Corregido

- Después de publicar, el navegador podía mostrar el HTML nuevo con el CSS viejo que tenía guardado (hasta 10
  minutos). Ahora cada publicación enlaza el CSS con el commit en la dirección.
