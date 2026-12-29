# Publicación de versiones

La versión de publicación se define en `VERSION`. Un cambio de ese archivo en un push a `main` activa el workflow de GitHub Actions. Si ya existe una release con esa versión, se omite la generación.

## Publicar una versión

1. Ajustá `releases/basic.json` para elegir diseño e idiomas incluidos.
2. Probá la configuración con `python3 scripts/build-release.py --dry-run`.
3. Cambiá `VERSION` a una versión nueva, por ejemplo `0.2.0`.
4. Subí los cambios a `main` y consultá el resultado en Actions y Releases.

El workflow genera un ZIP por idioma y un archivo `SHA256SUMS`. El perfil inicial incluye español e inglés estadounidense en formato vertical monocromático. Podés cambiarlo antes de publicar.

## Tamaño y costos

GitHub documenta un máximo de 1.000 archivos por release y menos de 2 GiB por archivo. No establece un límite total de tamaño o ancho de banda para Releases. El workflow comprueba el tamaño de cada ZIP.

Como referencia, una muestra local de 36 páginas por idioma dio una estimación de unos 57 MiB por idioma para 1.440 páginas. El tamaño final depende del texto y diseño.

Los ZIP se suben directamente a Releases. Los artefactos de Actions tienen cuotas de almacenamiento distintas. Los ejecutores macOS estándar son gratuitos en repositorios públicos; en repositorios privados consumen la cuota o generan cargos según el plan. El tiempo de generación también cuenta.

Fuentes: [GitHub Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases), [facturación de Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions).
