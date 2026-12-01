# Guía: publicar corvusbit.com en GitHub Pages

Para el dueño. Son unos 20 minutos más la espera del DNS y del certificado (de minutos a unas horas). Escrita el
2026-12-01: los menús de GitHub y del registrador pueden cambiar de nombre.

```mermaid
flowchart LR
    rama["Rama r.ceballos/*"] -->|PR| develop
    develop -->|el dueño decide| main
    rama -. CI: validar .-> ci1((✓))
    develop -. CI: validar .-> ci2((✓))
    main -->|CI: validar y publicar| pages["GitHub Pages"]
    pages --> dominio["corvusbit.com"]
```

## 1. Crear el repositorio

1. En GitHub, con la organización `corvusbit` creada: **New repository** → dueño `corvusbit`, nombre
   `corvusbit-web`, **Public** (Pages gratis exige repo público; el sitio es público igual) y **sin** README,
   licencia ni `.gitignore`, para que quede vacío.
2. Desde tu terminal, subí la rama de trabajo como `main` y `develop`:

   ```powershell
   git -C D:\Desarrollo\corvusbit-web remote add origin https://github.com/corvusbit/corvusbit-web.git
   git -C D:\Desarrollo\corvusbit-web push origin r.ceballos/FEAT_sitioInicial:main
   git -C D:\Desarrollo\corvusbit-web push origin r.ceballos/FEAT_sitioInicial:develop
   ```

   La primera rama que llega a un repo vacío queda como la principal: por eso `main` va primero.

## 2. Activar Pages

1. Repo → **Settings → Pages → Build and deployment → Source: GitHub Actions**.
2. **Actions** → *Sitio* → **Run workflow** sobre `main` (o esperá: corre solo con cada push a `main`). Al terminar,
   el sitio queda en `https://corvusbit.github.io/corvusbit-web/`.

## 3. Verificar el dominio en la organización

Evita que otro repo de GitHub pueda tomar corvusbit.com.

1. Organización → **Settings → Pages → Add a domain** → `corvusbit.com`.
2. GitHub muestra un registro **TXT** con nombre `_github-pages-challenge-corvusbit`. Cargalo en el DNS (paso 4) y
   volvé a tocar **Verify**.

## 4. Apuntar el dominio

El dominio se compró en el alta de Google Workspace, así que el DNS está en el registrador asociado de Google
(normalmente Squarespace Domains; el acceso está en la consola de Workspace → **Cuenta → Dominios**).

| Tipo | Nombre | Valor |
|---|---|---|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |
| CNAME | `www` | `corvusbit.github.io` |
| TXT | `_github-pages-challenge-corvusbit` | el valor que te dio GitHub |

- Si el registrador ya tenía registros **A** o **CNAME** para `@` o `www` (una página de "estacionado"), borralos.
- **No toques** los registros MX ni los TXT de SPF, DKIM, DMARC o la verificación de Google: son los del correo.

## 5. Dominio propio y HTTPS

1. Repo → **Settings → Pages → Custom domain** → `corvusbit.com` → **Save**. GitHub revisa el DNS.
2. Cuando aparezca el certificado (puede tardar hasta una hora), marcá **Enforce HTTPS**.
3. Probá `https://corvusbit.com` y `https://www.corvusbit.com`: el segundo tiene que llevar al primero.

## 6. Después

- **Search Console**: agregá corvusbit.com como propiedad de dominio (otro registro TXT). Es lo que habilita el
  editor verificado en Chrome Web Store.
- Los cambios del sitio van por rama `r.ceballos/*` → PR a `develop` → `main`. Sólo `main` publica.
