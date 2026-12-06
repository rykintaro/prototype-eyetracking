## Aufbau

```
gazeapp/
├── core/
│   ├── gaze_sample.py    einheitliches Datenformat (GazeSample, EyeData)
│   └── gaze_source.py    Schnittstelle, die jede Datenquelle erfüllt
├── sources/
│   └── mouse_source.py   simulierte Datenquelle (Maus, 60 Hz)
└── ui/
    └── gaze_view.py      Anzeige des Blickpunkts
main.py                   startet die Anwendung
```

Die Oberfläche kennt nur `GazeSample` und `GazeSource`. Welche Datenquelle verwendet wird, steht an genau einer Stelle in `main.py`. Ein Tobii-Adapter ersetzt später nur die Maus-Quelle, ohne Änderungen an Oberfläche oder Datenformat.

## Starten


```
py -3.10 -m venv .venv
.venv\Scripts\activate
pip install PySide6
python main.py
```

## Stand

- [x] Datenformat und Schnittstelle
- [x] Simulierte Datenquelle (Maus)
- [x] Live-Anzeige des Blickpunkts
- [ ] 
- [ ] 
...
