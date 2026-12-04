"""Reproductor PySide6 de Skizo_Suite adaptado para uso independiente."""
import os

from PySide6.QtCore import Qt, QUrl, Signal
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtMultimedia import QAudioOutput, QMediaPlayer
from PySide6.QtMultimediaWidgets import QVideoWidget
from PySide6.QtWidgets import (
    QHBoxLayout, QLabel, QPushButton, QSizePolicy, QSlider, QStyle, QVBoxLayout, QWidget,
)



class PantallaVideo(QVideoWidget):
    """El video; un clic avisa (para pausar o seguir)."""
    pulsada = Signal()

    def mousePressEvent(self, evento):
        if evento.button() == Qt.LeftButton:
            self.pulsada.emit()
        super().mousePressEvent(evento)


class Visor(QWidget):
    def __init__(self, sonido: bool = True, bucle: bool = True, pasos_con_flechas: bool = True):
        """`pasos_con_flechas=False` quita SOLO el atajo de fotograma a fotograma (las
        flechas): para cuando el que lo contiene ya usa esas teclas para otra cosa, como
        pasar de un plano a otro. El Espacio
        (pausa/sigue) se queda siempre, no choca con nada."""
        super().__init__()
        self.ruta = ""
        self.fps = 24.0
        self.fotogramas = 0
        self._seguia = False          # si estaba reproduciendo al empezar a arrastrar la barra
        caja = QVBoxLayout(self)
        caja.setContentsMargins(0, 0, 0, 0)
        caja.setSpacing(4)

        self.pantalla = PantallaVideo()
        self.pantalla.setMinimumHeight(150)
        self.pantalla.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.pantalla.setToolTip("Clic o Espacio: pausa / sigue")
        self.pantalla.pulsada.connect(self.alternar)
        caja.addWidget(self.pantalla, 1)

        self.reproductor = QMediaPlayer(self)
        self.audio = QAudioOutput(self)
        self.reproductor.setAudioOutput(self.audio)
        self.reproductor.setVideoOutput(self.pantalla)
        self.reproductor.mediaStatusChanged.connect(self._estado_medio)
        self.reproductor.playbackStateChanged.connect(self._pintar_boton)
        self.reproductor.positionChanged.connect(self._posicion)
        self.reproductor.durationChanged.connect(self._duracion)

        fila = QHBoxLayout()
        fila.setSpacing(4)
        estilo = self.style()
        self.boton_play = self._boton(estilo.standardIcon(QStyle.SP_MediaPause), "Pausa / sigue (Espacio)",
                                      self.alternar)
        fila.addWidget(self.boton_play)
        self.boton_atras = self._boton(estilo.standardIcon(QStyle.SP_MediaSeekBackward),
                                       "Un fotograma atras (flecha izquierda)", lambda: self.paso(-1))
        fila.addWidget(self.boton_atras)
        self.boton_adelante = self._boton(estilo.standardIcon(QStyle.SP_MediaSeekForward),
                                          "Un fotograma adelante (flecha derecha)", lambda: self.paso(1))
        fila.addWidget(self.boton_adelante)
        self.barra = QSlider(Qt.Horizontal)
        self.barra.setRange(0, 0)
        self.barra.sliderPressed.connect(self._barra_pulsada)
        self.barra.sliderMoved.connect(self.reproductor.setPosition)
        self.barra.sliderReleased.connect(self._barra_soltada)
        fila.addWidget(self.barra, 1)
        self.tiempo = QLabel("—")
        self.tiempo.setObjectName("ayuda")
        self.tiempo.setMinimumWidth(80)
        fila.addWidget(self.tiempo)
        self.boton_sonido = self._boton(estilo.standardIcon(QStyle.SP_MediaVolume), "Sonido si / no",
                                        self._sonido_cambiado, marcable=True)
        self.boton_sonido.setChecked(sonido)
        fila.addWidget(self.boton_sonido)
        self.boton_bucle = self._boton(estilo.standardIcon(QStyle.SP_BrowserReload),
                                       "Repetir al acabar si / no", None, marcable=True)
        self.boton_bucle.setChecked(bucle)
        fila.addWidget(self.boton_bucle)
        caja.addLayout(fila)
        self._sonido_cambiado()

        # Atajos mientras el foco este en el visor (no se roban el Espacio de un prompt)
        atajos = [(Qt.Key_Space, self.alternar)]
        if pasos_con_flechas:
            atajos += [(Qt.Key_Left, lambda: self.paso(-1)), (Qt.Key_Right, lambda: self.paso(1))]
        for tecla, accion in atajos:
            atajo = QShortcut(QKeySequence(tecla), self)
            atajo.setContext(Qt.WidgetWithChildrenShortcut)
            atajo.activated.connect(accion)
        self.setFocusPolicy(Qt.ClickFocus)
        self.pantalla.setFocusPolicy(Qt.ClickFocus)

    def _boton(self, icono, tip, accion, marcable=False):
        b = QPushButton()
        b.setObjectName("compacto")
        b.setIcon(icono)
        b.setToolTip(tip)
        b.setCheckable(marcable)
        if accion:
            b.clicked.connect(lambda _=False: accion())
        return b

    # -- poner un video -------------------------------------------------------------
    def poner(self, ruta: str, reproducir: bool = True, fps: float = 24.0, fotogramas: int = 0):
        """Carga un vídeo local con los metadatos que proporciona el programa anfitrión."""
        self.ruta = ruta or ""
        self.fps = fps if fps > 0 else 24.0
        self.fotogramas = max(0, fotogramas)
        self.reproductor.setSource(QUrl.fromLocalFile(os.path.abspath(ruta)) if ruta else QUrl())
        if reproducir and ruta:
            self.reproductor.play()
        elif ruta:
            # parado, QMediaPlayer no pinta nada hasta darle al play: el video se quedaba en
            # negro y parecia que no cargaba. En pausa si se ve el primer fotograma (medido: ~0,3 s)
            self.reproductor.pause()
        self._pintar_tiempo(0)

    def reproduciendo(self) -> bool:
        return self.reproductor.playbackState() == QMediaPlayer.PlayingState

    def alternar(self):
        if not self.ruta:
            return
        if self.reproduciendo():
            self.reproductor.pause()
        else:
            if self.reproductor.mediaStatus() == QMediaPlayer.EndOfMedia:
                self.reproductor.setPosition(0)
            self.reproductor.play()

    def pausar(self):
        if self.reproduciendo():
            self.reproductor.pause()

    def paso(self, n: int):
        """n fotogramas adelante (o atras), en pausa."""
        if not self.ruta:
            return
        self.pausar()
        ms = 1000.0 / (self.fps or 24.0)
        actual = int(self.reproductor.position() / ms)
        destino = max(0, actual + n)
        total = self.fotogramas or round(self.reproductor.duration() / ms)
        if total:
            destino = min(destino, total - 1)
        # medio fotograma dentro, para que el redondeo no caiga en el vecino
        self.reproductor.setPosition(int(destino * ms + ms / 2))

    # -- lo que dice el reproductor -------------------------------------------------
    def _estado_medio(self, estado):
        if estado == QMediaPlayer.EndOfMedia and self.boton_bucle.isChecked():
            self.reproductor.setPosition(0)
            self.reproductor.play()

    def _pintar_boton(self, *_):
        icono = QStyle.SP_MediaPause if self.reproduciendo() else QStyle.SP_MediaPlay
        self.boton_play.setIcon(self.style().standardIcon(icono))

    def _duracion(self, ms):
        self.barra.setRange(0, max(0, int(ms)))

    def _posicion(self, ms):
        if not self.barra.isSliderDown():
            self.barra.setValue(int(ms))
        self._pintar_tiempo(ms)

    def _pintar_tiempo(self, ms):
        total = self.reproductor.duration() / 1000.0
        actual = ms / 1000.0
        texto = f"{actual:.2f} / {total:.2f} s".replace(".", ",")
        if self.fotogramas:
            n = min(self.fotogramas, int(actual * self.fps) + 1)
            texto += f" · fotograma {n} de {self.fotogramas}"
        self.tiempo.setText(texto)

    def _barra_pulsada(self):
        self._seguia = self.reproduciendo()
        self.pausar()

    def _barra_soltada(self):
        self.reproductor.setPosition(self.barra.value())
        if self._seguia:
            self.reproductor.play()

    def _sonido_cambiado(self):
        si = self.boton_sonido.isChecked()
        self.audio.setMuted(not si)
        icono = QStyle.SP_MediaVolume if si else QStyle.SP_MediaVolumeMuted
        self.boton_sonido.setIcon(self.style().standardIcon(icono))


def main():
    import argparse
    from pathlib import Path
    from PySide6.QtWidgets import QApplication

    parser = argparse.ArgumentParser(description="Compara dos vídeos locales con el visor de Skizo_Suite.")
    parser.add_argument("original", type=Path, nargs="?")
    parser.add_argument("version", type=Path, nargs="?")
    parser.add_argument("--fps", type=float, default=24.0, help="Frecuencia de fotogramas de los dos vídeos.")
    args = parser.parse_args()
    if (args.original is None) != (args.version is None):
        parser.error("indica dos vídeos o inicia sin argumentos para abrir la muestra")
    muestra = args.original is None
    carpeta = Path(__file__).resolve().parent
    original = carpeta / "muestra-referencia.mp4" if muestra else args.original
    version = carpeta / "muestra-version.mp4" if muestra else args.version
    for ruta in (original, version):
        if not ruta.is_file():
            parser.error(f"el archivo no existe: {ruta}")
    if not 0 < args.fps < float("inf"):
        parser.error("--fps debe ser un número positivo y finito")

    app = QApplication.instance() or QApplication([])
    ventana = QWidget()
    ventana.setWindowTitle("Skizo_Suite · Visor de demostración")
    contenido = QVBoxLayout(ventana)
    if muestra:
        contenido.addWidget(QLabel("Material sintético para probar la reproducción."))
    columnas = QHBoxLayout()
    contenido.addLayout(columnas)
    for etiqueta, ruta in (("Referencia", original), ("Versión", version)):
        columna = QVBoxLayout()
        columna.addWidget(QLabel(etiqueta))
        visor = Visor(sonido=False)
        columna.addWidget(visor)
        columnas.addLayout(columna)
        visor.poner(str(ruta), reproducir=False, fps=24.0 if muestra else args.fps)
    ventana.resize(1080, 420)
    ventana.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())

