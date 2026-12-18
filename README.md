# DescargarYT

Aplicacion de escritorio para descargar videos de YouTube como archivos MP4. La interfaz permite pegar el enlace, elegir la carpeta de destino y ver el progreso de la descarga.

## Requisitos

- Windows
- Python 3.9 o posterior
- Conexion a Internet

## Instalacion

Abre PowerShell en la carpeta del proyecto y crea un entorno virtual:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Si PowerShell impide activar el entorno virtual, puedes instalar las dependencias con `py -m pip install -r requirements.txt` y ejecutar la aplicacion con `py descargarYT.py`.

## Uso

Con el entorno virtual activado, ejecuta:

```powershell
python descargarYT.py
```

Pega un enlace de YouTube (`youtube.com` o `youtu.be`), selecciona la carpeta de destino si lo deseas y pulsa **DESCARGAR VIDEO**. De forma predeterminada, los archivos se guardan en la carpeta `Downloads` del usuario.

La aplicacion descarga en MP4. Si YouTube ofrece audio y video en pistas separadas, usa `imageio-ffmpeg` para combinarlas.

## Dependencias

- `pytubefix`: acceso a los streams de video.
- `imageio-ffmpeg`: combinacion de pistas de audio y video cuando sea necesaria.

## Uso responsable

Usa esta aplicacion solo con contenido que tengas derecho a descargar. Respeta los derechos de autor, las condiciones de servicio de YouTube y la legislacion aplicable.
