import re
import subprocess
import ctypes
import tempfile
from pathlib import Path
from queue import Empty, Queue
from threading import Thread
from ctypes import wintypes
from tkinter import Button, Entry, Frame, Label, StringVar, Tk, filedialog, messagebox, ttk
from urllib.parse import urlparse

from pytubefix import YouTube


class YouTubeDownloader:
    BACKGROUND = "#0f0f0f"
    SURFACE = "#181818"
    INPUT_BACKGROUND = "#242424"
    TEXT = "#f1f1f1"
    MUTED_TEXT = "#aaaaaa"
    YOUTUBE_RED = "#ff0000"

    def __init__(self, root: Tk) -> None:
        self.root = root
        self.root.title("Descargar de YouTube")
        self.root.geometry("620x520")
        self.root.minsize(500, 500)
        self.root.configure(background=self.BACKGROUND)
        self.root.option_add("*Font", ("Agency FB", 14))

        self.events: Queue[tuple[str, object]] = Queue()
        default_folder = Path.home() / "Downloads"
        self.folder = default_folder if default_folder.is_dir() else Path.home()

        self.url_var = StringVar()
        self.folder_var = StringVar(value=str(self.folder))
        self.status_var = StringVar(value="Pega el enlace del video para comenzar.")

        self.style = ttk.Style(root)
        self.style.theme_use("clam")
        self.style.configure(
            "YouTube.Horizontal.TProgressbar",
            troughcolor=self.INPUT_BACKGROUND,
            background=self.YOUTUBE_RED,
            bordercolor=self.INPUT_BACKGROUND,
            lightcolor=self.YOUTUBE_RED,
            darkcolor=self.YOUTUBE_RED,
            thickness=12,
        )

        border = Frame(root, background=self.YOUTUBE_RED, padx=2, pady=2)
        border.pack(fill="both", expand=True, padx=18, pady=18)
        frame = Frame(border, background=self.SURFACE, padx=26, pady=22)
        frame.pack(fill="both", expand=True)
        frame.columnconfigure(0, weight=1)

        Label(
            frame,
            text="DESCARGAR DE YOUTUBE",
            background=self.SURFACE,
            foreground=self.TEXT,
            font=("Agency FB", 24, "bold"),
        ).grid(row=0, column=0, columnspan=2, sticky="w")
        Frame(frame, background=self.YOUTUBE_RED, height=2).grid(
            row=1, column=0, columnspan=2, sticky="ew", pady=(5, 18)
        )

        Label(
            frame,
            text="Enlace del video",
            background=self.SURFACE,
            foreground=self.TEXT,
        ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(0, 5))
        self.url_entry = Entry(
            frame,
            textvariable=self.url_var,
            background=self.INPUT_BACKGROUND,
            foreground=self.TEXT,
            insertbackground=self.TEXT,
            relief="flat",
            highlightthickness=1,
            highlightbackground="#444444",
            highlightcolor=self.YOUTUBE_RED,
        )
        self.url_entry.grid(
            row=3, column=0, columnspan=2, sticky="ew", ipady=8, pady=(0, 15)
        )

        Label(
            frame,
            text="Guardar en",
            background=self.SURFACE,
            foreground=self.TEXT,
        ).grid(row=4, column=0, columnspan=2, sticky="w", pady=(0, 5))
        Entry(
            frame,
            textvariable=self.folder_var,
            state="readonly",
            readonlybackground=self.INPUT_BACKGROUND,
            foreground=self.TEXT,
            relief="flat",
            highlightthickness=1,
            highlightbackground="#444444",
            highlightcolor=self.YOUTUBE_RED,
        ).grid(row=5, column=0, sticky="ew", ipady=7, padx=(0, 9), pady=(0, 16))
        Button(
            frame,
            text="Elegir carpeta",
            command=self.choose_folder,
            background="#303030",
            foreground=self.TEXT,
            activebackground="#454545",
            activeforeground=self.TEXT,
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=5,
        ).grid(row=5, column=1, sticky="ew", pady=(0, 16))

        self.progress = ttk.Progressbar(
            frame,
            mode="determinate",
            maximum=100,
            style="YouTube.Horizontal.TProgressbar",
        )
        self.progress.grid(row=6, column=0, columnspan=2, sticky="ew", pady=(0, 9))
        Label(
            frame,
            textvariable=self.status_var,
            wraplength=500,
            anchor="w",
            background=self.SURFACE,
            foreground=self.MUTED_TEXT,
        ).grid(row=7, column=0, columnspan=2, sticky="ew", pady=(0, 14))

        self.download_button = Button(
            frame,
            text="DESCARGAR VIDEO",
            command=self.start_download,
            background=self.YOUTUBE_RED,
            foreground="#ffffff",
            activebackground="#cc0029",
            activeforeground="#ffffff",
            disabledforeground="#aaaaaa",
            relief="flat",
            cursor="hand2",
            pady=9,
            font=("Agency FB", 16, "bold"),
        )
        self.download_button.grid(row=8, column=0, columnspan=2, sticky="ew")

        self.root.after(100, self.process_events)

    def choose_folder(self) -> None:
        selected = filedialog.askdirectory(
            title="Selecciona la carpeta de destino",
            initialdir=self.folder_var.get(),
            parent=self.root,
        )
        if selected:
            self.folder = Path(selected)
            self.folder_var.set(selected)

    def start_download(self) -> None:
        url = self.url_var.get().strip()
        parsed = urlparse(url)
        host = (parsed.hostname or "").lower()
        if parsed.scheme not in {"http", "https"} or not (
            host == "youtu.be" or host == "youtube.com" or host.endswith(".youtube.com")
        ):
            messagebox.showerror(
                "Enlace no válido",
                "Ingresa un enlace válido de YouTube (youtube.com o youtu.be).",
            )
            return

        self.download_button.configure(state="disabled")
        self.progress.configure(value=0)
        self.status_var.set("Conectando con YouTube...")
        Thread(target=self.download_video, args=(url, self.folder), daemon=True).start()

    def download_video(self, url: str, folder: Path, client: str = "WEB") -> None:
        try:
            video = YouTube(
                url,
                client=client,
                on_progress_callback=self.report_progress,
            )
            streams = video.streams
            progressive_stream = (
                streams.filter(progressive=True, file_extension="mp4")
                .order_by("resolution")
                .desc()
                .first()
            )

            if progressive_stream is not None:
                downloaded_file = progressive_stream.download(output_path=str(folder))
            else:
                video_stream = max(
                    (
                        stream
                        for stream in streams
                        if stream.subtype == "mp4"
                        and stream.includes_video_track
                        and not stream.includes_audio_track
                    ),
                    key=lambda stream: int(stream.resolution.rstrip("p")),
                    default=None,
                )
                audio_stream = max(
                    (
                        stream
                        for stream in streams
                        if stream.subtype == "mp4"
                        and stream.includes_audio_track
                        and not stream.includes_video_track
                    ),
                    key=lambda stream: int(stream.abr.removesuffix("kbps")),
                    default=None,
                )
                if video_stream is None or audio_stream is None:
                    raise RuntimeError(
                        "YouTube no ofrece pistas de video y audio MP4 compatibles "
                        "para este enlace."
                    )

                safe_title = re.sub(
                    r'[<>:"/\\|?*\x00-\x1f]', "_", video.title
                ).strip(" .")
                if not safe_title:
                    safe_title = "video"
                output_file = folder / f"{safe_title}.mp4"
                self.events.put(("status", "Descargando las pistas de video y audio..."))

                with tempfile.TemporaryDirectory(
                    prefix="youtube-download-", dir=folder
                ) as temp_folder:
                    video_file = video_stream.download(
                        output_path=temp_folder,
                        filename="video.mp4",
                    )
                    audio_file = audio_stream.download(
                        output_path=temp_folder,
                        filename="audio.mp4",
                    )
                    self.events.put(("status", "Combinando video y audio..."))
                    merged_file = Path(temp_folder) / "merged.mp4"
                    try:
                        import imageio_ffmpeg
                    except ImportError as exc:
                        raise RuntimeError(
                            "Este video requiere combinar pistas separadas. "
                            "Instala imageio-ffmpeg para habilitar esa función."
                        ) from exc

                    result = subprocess.run(
                        [
                            imageio_ffmpeg.get_ffmpeg_exe(),
                            "-y",
                            "-i",
                            video_file,
                            "-i",
                            audio_file,
                            "-c",
                            "copy",
                            "-movflags",
                            "+faststart",
                            str(merged_file),
                        ],
                        capture_output=True,
                        text=True,
                        check=False,
                        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                    )
                    if result.returncode != 0:
                        details = result.stderr.strip().splitlines()
                        raise RuntimeError(
                            "No se pudieron combinar las pistas de video y audio."
                            + (f"\n{details[-1]}" if details else "")
                        )
                    if not merged_file.is_file():
                        raise RuntimeError("FFmpeg no generó el archivo MP4 combinado.")
                    merged_file.replace(output_file)
                downloaded_file = str(output_file)

            self.events.put(("complete", downloaded_file))
        except Exception as exc:
            details = str(exc) or repr(exc)
            if client == "WEB" and (
                "SABR" in details.upper()
                or "PoToken" in details
                or "Protection" in details
            ):
                self.events.put(("status", "Reintentando con otro cliente de YouTube..."))
                self.download_video(url, folder, client="ANDROID")
                return
            self.events.put(("error", details))

    def report_progress(
        self, stream: object, _chunk: bytes, bytes_remaining: int
    ) -> None:
        del _chunk
        total = getattr(stream, "filesize", 0)
        if total:
            percentage = max(0, min(100, int((total - bytes_remaining) * 100 / total)))
            self.events.put(("progress", percentage))

    def process_events(self) -> None:
        try:
            while True:
                event, value = self.events.get_nowait()
                if event == "progress":
                    percentage = int(value)
                    self.progress.configure(value=percentage)
                    self.status_var.set(f"Descargando... {percentage}%")
                elif event == "status":
                    self.status_var.set(str(value))
                elif event == "complete":
                    self.progress.configure(value=100)
                    self.status_var.set(f"Descarga completa: {Path(str(value)).name}")
                    self.download_button.configure(state="normal")
                    self.notify_windows_completion()
                    messagebox.showinfo(
                        "Descarga completa",
                        f"El video se guardó en:\n{value}",
                        parent=self.root,
                    )
                elif event == "error":
                    self.status_var.set("No se pudo completar la descarga.")
                    self.download_button.configure(state="normal")
                    messagebox.showerror(
                        "Error al descargar",
                        f"No se pudo descargar el video.\n\nDetalle: {value}",
                        parent=self.root,
                    )
        except Empty:
            pass
        self.root.after(100, self.process_events)

    def notify_windows_completion(self) -> None:
        import winsound

        winsound.MessageBeep(winsound.MB_ICONASTERISK)

        class FlashInfo(ctypes.Structure):
            _fields_ = [
                ("size", wintypes.UINT),
                ("window", wintypes.HWND),
                ("flags", wintypes.DWORD),
                ("count", wintypes.UINT),
                ("timeout", wintypes.DWORD),
            ]

        flash_info = FlashInfo(
            ctypes.sizeof(FlashInfo),
            self.root.winfo_id(),
            0x00000003,
            5,
            0,
        )
        ctypes.windll.user32.FlashWindowEx(ctypes.byref(flash_info))


if __name__ == "__main__":
    app = Tk()
    YouTubeDownloader(app)
    app.mainloop()
