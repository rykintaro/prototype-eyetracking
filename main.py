import sys

from PySide6.QtWidgets import QApplication, QMainWindow

from gazeapp.sources.mouse_source import MouseSource
from gazeapp.ui.gaze_view import GazeView


def main() -> None:
    app = QApplication(sys.argv)

    #window with the gaze view as its content
    view = GazeView()
    window = QMainWindow()
    window.setCentralWidget(view)
    window.resize(1000, 700)

    #the only place that knows which data source is used
    source = MouseSource()
    window.setWindowTitle(f"Gaze prototype - {source.name}")

    #send every sample to the view and print it in the terminal
    def on_sample(sample):
        view.sample_received.emit(sample)
        print(sample.timestamp_us, sample.gaze_point())

    source.start(on_sample)
    window.show()
    app.exec()
    source.stop()


if __name__ == "__main__":
    main()