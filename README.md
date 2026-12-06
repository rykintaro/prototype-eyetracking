# Prototyp: Cross-Plattform Eye-Tracking-Software

Prototyp zur Bachelorarbeit „Cross-Plattform Eye-Tracking-Software für Tobii-Eyetracker“ (FH Vorarlberg).

**Autor:** Ali Kilci · **Betreuer:** Walter Ritter · **Stand:** Dezember 2026

## Ziel des Prototyps

Der Prototyp zeigt das Grundgerüst der modularen Architektur, noch ohne Eyetracker. Statt eines Geräts liefert die Maus simulierte Blickdaten. Die Oberfläche zeigt den Blickpunkt live als Punkt an und gibt die Daten zusätzlich im Terminal aus.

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

Voraussetzung: Python 3.10 (passend zum Tobii Pro SDK)

```
py -3.10 -m venv .venv
.venv\Scripts\activate
pip install PySide6
python main.py
```

Unter macOS und Linux wird die Umgebung mit `source .venv/bin/activate` aktiviert.

## Stand und nächste Schritte

- [x] Datenformat und Schnittstelle
- [x] Simulierte Datenquelle (Maus)
- [x] Live-Anzeige des Blickpunkts
- [ ] Aufzeichnung als CSV
- [ ] Tobii-Adapter für das Altgerät (SDK 1.x)
- [ ] Kalibrierung
- [ ] Fixationserkennung (I-VT), Heatmap und Gaze Plot
