"""Demostración navegable de Skizo_Suite con material sintético."""

import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QPushButton, QScrollArea, QTabWidget,
    QVBoxLayout, QWidget,
)

from visor_qt import Visor


CARPETA = Path(__file__).resolve().parent
PESTANAS = (
    ("Vídeo · SCAIL", "suite-01-video-scail.png"),
    ("Imágenes · Qwen 2.1", "suite-02-imagenes.png"),
    ("Vídeo largo · H3", "suite-03-video-largo.png"),
    ("Cambio · H3", "suite-04-cambio.png"),
    ("Cambio de luz", "suite-05-cambio-luz.png"),
    ("Combinar fondo y luz", "suite-06-fondo-y-luz.png"),
    ("Comprobar referencias", "suite-07-referencias.png"),
)


class Captura(QScrollArea):
    def __init__(self, titulo, archivo):
        super().__init__()
        self.imagen = QPixmap(str(CARPETA / archivo))
        self.etiqueta = QLabel()
        self.etiqueta.setAccessibleName(titulo)
        self.etiqueta.setAlignment(Qt.AlignHCenter | Qt.AlignTop)
        self.setWidget(self.etiqueta)
        self._ajustar()

    def resizeEvent(self, evento):
        super().resizeEvent(evento)
        self._ajustar()

    def _ajustar(self):
        if self.imagen.isNull():
            self.etiqueta.setText("La captura no está disponible.")
            self.etiqueta.adjustSize()
            return
        ancho = min(self.imagen.width(), max(1000, self.viewport().width() - 12))
        imagen = self.imagen.scaledToWidth(ancho, Qt.SmoothTransformation)
        self.etiqueta.setPixmap(imagen)
        self.etiqueta.resize(imagen.size())


class Revision(QWidget):
    def __init__(self):
        super().__init__()
        caja = QVBoxLayout(self)
        columnas = QHBoxLayout()
        self.visores = []
        for titulo, archivo in (
            ("Referencia", "muestra-referencia.mp4"),
            ("Versión", "muestra-version.mp4"),
        ):
            columna = QVBoxLayout()
            columna.addWidget(QLabel(titulo))
            visor = Visor(sonido=False, bucle=False, pasos_con_flechas=False)
            visor.poner(str(CARPETA / archivo), reproducir=False, fps=24, fotogramas=120)
            columna.addWidget(visor)
            columnas.addLayout(columna)
            self.visores.append(visor)
        caja.addLayout(columnas, 1)

        controles = QHBoxLayout()
        caja.addLayout(controles)
        for titulo, accion in (
            ("Reproducir ambos", self.reproducir),
            ("Pausar", self.pausar),
            ("Reiniciar", self.reiniciar),
            ("◀ 1 fotograma", lambda: self.paso(-1)),
            ("1 fotograma ▶", lambda: self.paso(1)),
        ):
            boton = QPushButton(titulo)
            boton.clicked.connect(accion)
            controles.addWidget(boton)
        controles.addStretch()

    def reproducir(self):
        for visor in self.visores:
            reproductor = visor.reproductor
            if reproductor.duration() and reproductor.position() >= reproductor.duration():
                reproductor.setPosition(0)
            reproductor.play()

    def pausar(self):
        for visor in self.visores:
            visor.pausar()

    def reiniciar(self):
        self.pausar()
        for visor in self.visores:
            visor.reproductor.setPosition(0)

    def paso(self, cantidad):
        for visor in self.visores:
            visor.paso(cantidad)


def main():
    app = QApplication.instance() or QApplication(sys.argv)
    ventana = QWidget()
    ventana.setWindowTitle("Skizo_Suite · Demostración académica")
    ventana.setStyleSheet(
        "QWidget { background: #1c1c25; color: #eeeef4; }"
        "QPushButton, QTabBar::tab { background: #2a2a35; padding: 8px; }"
        "QTabBar::tab:selected { border-bottom: 2px solid #ff486c; }"
    )
    caja = QVBoxLayout(ventana)
    aviso = QLabel(
        "Recorrido de la interfaz con capturas de la Suite. "
        "«Comprobar vídeo» permite reproducir dos clips de muestra."
    )
    aviso.setWordWrap(True)
    caja.addWidget(aviso)
    tabs = QTabWidget()
    for titulo, archivo in PESTANAS:
        tabs.addTab(Captura(titulo, archivo), titulo)
    revision = Revision()
    tabs.addTab(revision, "Comprobar vídeo")
    tabs.currentChanged.connect(lambda _: revision.pausar())
    caja.addWidget(tabs)
    ventana.resize(1440, 900)
    ventana.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
