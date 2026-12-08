# Fuentes autohospedadas · Sistema Cota (`BSK-010`)

Todas las fuentes de **blandskron.cl** tienen licencia **SIL Open Font License 1.1** (ver [`licencias/`](licencias/)) y se sirven localmente en formato **WOFF2** sin peticiones a dominios externos.

## Inventario

| Archivo | Familia | Estilo / Peso | Ejes variables | Peso aprox. |
| --- | --- | --- | --- | --- |
| `archivo-var.woff2` | Archivo | Normal · 100–900 | `wght` 100–900, `wdth` 62–125 | 80,8 KiB |
| `source-serif-4-var.woff2` | Source Serif 4 | Normal · 400–600 | `opsz` 8–60, `wght` 400–600 | 71,2 KiB |
| `source-serif-4-italic-var.woff2` | Source Serif 4 | Itálica · 400 | `opsz` 8–60 | 45,8 KiB |
| `plex-mono-400.woff2` | IBM Plex Mono | Normal · 400 | Estática | 8,3 KiB |
| `plex-mono-500.woff2` | IBM Plex Mono | Normal · 500 | Estática | 8,4 KiB |

**Total:** 214,5 KiB (219.652 bytes, dentro del presupuesto de ≤ 220 KB).

## Rango Unicode (subconjunto latino, `03-design-system.md` §3)

```text
U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215
```

Incluye todos los caracteres del español (`áéíóúÁÉÍÓÚñÑüÜ¿¡`), comillas latinas (`«»`), punto medio (`·`), símbolo de derechos de autor (`©`) y cifras tabulares (`tnum`).

## Orígenes oficiales (`google/fonts`, rama `main`)

- `ofl/archivo/Archivo[wdth,wght].ttf` y `ofl/archivo/OFL.txt`
- `ofl/sourceserif4/SourceSerif4[opsz,wght].ttf`, `ofl/sourceserif4/SourceSerif4-Italic[opsz,wght].ttf` y `ofl/sourceserif4/OFL.txt`
- `ofl/ibmplexmono/IBMPlexMono-Regular.ttf`, `ofl/ibmplexmono/IBMPlexMono-Medium.ttf` y `ofl/ibmplexmono/OFL.txt`

## Comandos exactos de generación (PowerShell + `fonttools[woff]`)

Con los TTF originales descargados en una carpeta temporal `$src` y el entorno virtual `web/.venv`:

```powershell
$py = ".\.venv\Scripts\python.exe"
$fontsDir = ".\static\fonts"
$unicodes = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215"
$feats = "--layout-features+=tnum"
$dropFeats = "--layout-features-=frac,numr,dnom"

# 1. Archivo variable (wght 100-900, wdth 62-125)
& $py -m fontTools.subset "$src\Archivo-var.ttf" `
    --output-file="$fontsDir\archivo-var.woff2" `
    --flavor=woff2 --unicodes=$unicodes --no-hinting $feats $dropFeats

# 2. Source Serif 4 normal (opsz 8-60, wght 400-600)
& $py -m fontTools.subset "$src\SourceSerif4-var.ttf" `
    --output-file="$src\ss4-sub.ttf" `
    --unicodes=$unicodes --no-hinting $feats $dropFeats
& $py -m fontTools.varLib.instancer "$src\ss4-sub.ttf" "opsz=8:60" "wght=400:600" -o "$src\ss4-inst.ttf"
& $py -m fontTools.subset "$src\ss4-inst.ttf" `
    --output-file="$fontsDir\source-serif-4-var.woff2" `
    --flavor=woff2 --unicodes=$unicodes --no-hinting $feats $dropFeats

# 3. Source Serif 4 itálica 400 (opsz 8-60)
& $py -m fontTools.subset "$src\SourceSerif4-Italic-var.ttf" `
    --output-file="$src\ss4i-sub.ttf" `
    --unicodes=$unicodes --no-hinting $feats $dropFeats
& $py -m fontTools.varLib.instancer "$src\ss4i-sub.ttf" "opsz=8:60" "wght=400" -o "$src\ss4i-inst.ttf"
& $py -m fontTools.subset "$src\ss4i-inst.ttf" `
    --output-file="$fontsDir\source-serif-4-italic-var.woff2" `
    --flavor=woff2 --unicodes=$unicodes --no-hinting $feats $dropFeats

# 4. IBM Plex Mono 400 y 500
& $py -m fontTools.subset "$src\IBMPlexMono-Regular.ttf" `
    --output-file="$fontsDir\plex-mono-400.woff2" `
    --flavor=woff2 --unicodes=$unicodes --no-hinting $feats $dropFeats
& $py -m fontTools.subset "$src\IBMPlexMono-Medium.ttf" `
    --output-file="$fontsDir\plex-mono-500.woff2" `
    --flavor=woff2 --unicodes=$unicodes --no-hinting $feats $dropFeats
```
