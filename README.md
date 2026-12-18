# DescargarTY

Aplicación de escritorio desarrollada en Python para descargar videos de YouTube en formato MP4 mediante una interfaz gráfica intuitiva.

Permite introducir enlaces, seleccionar una carpeta de destino, visualizar el progreso de descarga y gestionar la combinación de pistas de audio y video cuando es necesario.

## 🚀 Características principales

- Interfaz gráfica personalizada.
- Validación de enlaces de YouTube.
- Descarga de videos en formato MP4.
- Selección de carpeta de destino.
- Selección automática de la mejor resolución disponible compatible.
- Barra de progreso durante la descarga.
- Procesamiento en segundo plano.
- Combinación de pistas independientes de audio y video.
- Notificaciones al finalizar el proceso.
- Manejo de errores y reintentos.

## 🛠️ Tecnologías utilizadas

- **Python:** lenguaje principal.
- **Tkinter / ttk:** desarrollo de interfaz gráfica.
- **pytubefix:** obtención de información y streams de video.
- **imageio-ffmpeg:** integración de FFmpeg para combinar audio y video.
- **Threading:** ejecución de tareas en segundo plano.
- **Queue:** comunicación entre el proceso de descarga y la interfaz.
- **Pathlib:** gestión de archivos y directorios.
- **Subprocess:** ejecución de procesos externos.

## 📋 Requisitos

- Windows.
- Python 3.9 o posterior.
- Conexión a Internet.

## 📦 Instalación

Clona el repositorio:

```bash
git clone https://github.com/OsCardenas7/DescargarTY.git
cd DescargarTY
```

Crea un entorno virtual:

```bash
py -m venv .venv
```

Activa el entorno:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

## ▶️ Ejecución

Inicia la aplicación:

```bash
python descargarYT.py
```

## 📖 Funcionamiento

1. Ejecuta la aplicación.
2. Introduce un enlace válido de YouTube.
3. Selecciona la carpeta donde deseas guardar el archivo.
4. Pulsa el botón de descarga.
5. Consulta el progreso desde la interfaz.
6. Una vez finalizada, encontrarás el archivo MP4 en la carpeta seleccionada.

## ⚙️ Consideraciones técnicas

- La aplicación utiliza pistas progresivas cuando están disponibles.
- Cuando el video y el audio se ofrecen por separado, utiliza FFmpeg para combinarlos.
- La descarga depende de la disponibilidad de los streams y de la compatibilidad de la biblioteca con YouTube.
- Las dependencias se instalan mediante `requirements.txt`.

## ⚖️ Uso responsable

Utiliza esta herramienta únicamente con contenido que tengas autorización para descargar. Respeta los derechos de autor, las condiciones de servicio de YouTube y la legislación aplicable.

## 👨‍💻 Autor

**Oscar Cárdenas**

Ingeniero de Sistemas | Especialista en Desarrollo de Software

- GitHub: https://github.com/OsCardenas7
- LinkedIn: https://www.linkedin.com/in/oscar-cardenas-aroca-a9a82522b/

---

Proyecto personal desarrollado con fines prácticos y de aprendizaje en programación y desarrollo de aplicaciones de escritorio.
