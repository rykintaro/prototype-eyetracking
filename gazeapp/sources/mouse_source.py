import time

from PySide6.QtCore import QTimer
from PySide6.QtGui import QCursor, QGuiApplication

from gazeapp.core.gaze_sample import EyeData, GazeSample
from gazeapp.core.gaze_source import GazeSource, SampleCallback


#simulated data source: mouse position is used as gaze point
class MouseSource(GazeSource):

    #rate_hz: samples per second, 60 like many eye trackers
    def __init__(self, rate_hz: int = 60):
        self._on_sample: SampleCallback | None = None
        
        #timer calls _tick regularly
        self._timer = QTimer()
        self._timer.setInterval(int(1000 / rate_hz))
        self._timer.timeout.connect(self._tick)

    @property
    def name(self) -> str:
        return "Mouse (simulated)"

    def start(self, on_sample: SampleCallback) -> None:
        self._on_sample = on_sample
        self._timer.start()

    def stop(self) -> None:
        self._timer.stop()

    #read mouse position and send one sample
    def _tick(self) -> None:
        screen = QGuiApplication.primaryScreen().geometry()
        pos = QCursor.pos()

        #normalize to 0..1 like the Tobii SDK
        x = (pos.x() - screen.x()) / screen.width()
        y = (pos.y() - screen.y()) / screen.height()

        #mouse outside the main screen counts as invalid
        valid = 0 <= x <= 1 and 0 <= y <= 1
        eye = EyeData(gaze_x=x, gaze_y=y, pupil_mm=None, origin_mm=None, valid=valid)

        #monotonic clock in microseconds, never jumps backwards
        sample = GazeSample(timestamp_us=time.monotonic_ns() // 1000, left=eye, right=eye)
        self._on_sample(sample)