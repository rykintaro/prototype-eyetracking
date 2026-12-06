from PySide6.QtCore import QPointF, Qt, Signal
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QWidget

from gazeapp.core.gaze_sample import GazeSample


#widget that shows the current gaze point as a red dot
class GazeView(QWidget):

    #signal carries a sample safely from any thread into the UI thread
    sample_received = Signal(object)

    def __init__(self):
        super().__init__()
        self._point: tuple[float, float] | None = None
        self.sample_received.connect(self._on_sample)

    #runs in the UI thread: keep the newest gaze point and redraw
    def _on_sample(self, sample: GazeSample) -> None:
        self._point = sample.gaze_point()
        self.update()

    #called by Qt whenever the widget has to be drawn
    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("white"))
        if self._point is None:
            return

        #0..1 on the screen -> pixel on the screen -> pixel in this widget
        screen = self.screen().geometry()
        on_screen = QPointF(screen.x() + self._point[0] * screen.width(),
                            screen.y() + self._point[1] * screen.height())
        in_widget = self.mapFromGlobal(on_screen)

        painter.setRenderHint(QPainter.Antialiasing)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(220, 40, 40, 180))
        painter.drawEllipse(in_widget, 12, 12)