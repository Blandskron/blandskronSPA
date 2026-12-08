# Fuentes autohospedadas · Blandskron Corporativo v2 (`BSK-010`)

Todas las fuentes de **blandskron.cl** tienen licencia **SIL Open Font License 1.1** (ver [`licencias/`](licencias/)) y se sirven localmente en formato **WOFF2** sin peticiones a Google Fonts ni otros dominios externos.

## Inventario

| Archivo | Familia | Estilo / Peso | Ejes variables | Peso aprox. |
| --- | --- | --- | --- | --- |
| `manrope-var.woff2` | Manrope | Normal · 200–800 | `wght` 200–800 | 22,4 KiB |
| `inter-var.woff2` | Inter | Normal · 400–600 | `opsz` 14–32, `wght` 400–600 | 42,8 KiB |
| `plex-mono-400.woff2` | IBM Plex Mono | Normal · 400 | Estática | 8,3 KiB |
| `plex-mono-500.woff2` | IBM Plex Mono | Normal · 500 | Estática | 8,4 KiB |

**Total:** 81,9 KiB (83.828 bytes, muy por debajo del presupuesto máximo de ≤ 220 KB).

## Rango Unicode (subconjunto latino)

```text
U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215
```

Incluye todos los caracteres del español (`áéíóúÁÉÍÓÚñÑüÜ¿¡`), comillas latinas (`«»`), punto medio (`·`), símbolo `©` y cifras tabulares (`tnum`).

## Comandos exactos de generación (PowerShell + `fonttools[woff]`)

Con los TTF originales de `google/fonts` (`ofl/manrope/Manrope[wght].ttf`, `ofl/inter/Inter[opsz,wght].ttf` y `ofl/ibmplexmono/IBMPlexMono-{Regular,Medium}.ttf`) en `$src`:

```powershell
$py = ".\.venv\Scripts\python.exe"
$fontsDir = ".\static\fonts"
$unicodes = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215"
$feats = "--layout-features+=tnum"
$dropFeats = "--layout-features-=frac,numr,dnom"

# 1. Manrope variable (wght 200-800)
& $py -m fontTools.subset "$src\Manrope-var.ttf" `
    --output-file="$fontsDir\manrope-var.woff2" `
    --flavor=woff2 --unicodes=$unicodes --no-hinting $feats $dropFeats

# 2. Inter variable (opsz 14-32, wght 400-600)
& $py -m fontTools.subset "$src\Inter-var.ttf" `
    --output-file="$src\inter-sub.ttf" `
    --unicodes=$unicodes --no-hinting $feats $dropFeats
& $py -m fontTools.varLib.instancer "$src\inter-sub.ttf" "wght=400:600" -o "$src\inter-inst.ttf"
& $py -m fontTools.subset "$src\inter-inst.ttf" `
    --output-file="$fontsDir\inter-var.woff2" `
    --flavor=woff2 --unicodes=$unicodes --no-hinting $feats $dropFeats

# 3. IBM Plex Mono 400 y 500
& $py -m fontTools.subset "$src\IBMPlexMono-Regular.ttf" `
    --output-file="$fontsDir\plex-mono-400.woff2" `
    --flavor=woff2 --unicodes=$unicodes --no-hinting $feats $dropFeats
& $py -m fontTools.subset "$src\IBMPlexMono-Medium.ttf" `
    --output-file="$fontsDir\plex-mono-500.woff2" `
    --flavor=woff2 --unicodes=$unicodes --no-hinting $feats $dropFeats
```
