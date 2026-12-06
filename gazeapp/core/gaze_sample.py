from dataclasses import dataclass


#gaze data of one eye
#frozen: a sample cannot be changed after creation
@dataclass(frozen=True)
class EyeData:
    #gaze point x on screen, normalized 0..1 (None = no value)
    gaze_x: float | None

    #gaze point y on screen, normalized 0..1 (0,0 = top left)
    gaze_y: float | None

    #pupil diameter in mm
    pupil_mm: float | None

    #eye position in space in mm, needed later for I-VT
    origin_mm: tuple[float, float, float] | None

    #True if the measurement for this eye is valid
    valid: bool


#one measurement of both eyes, same format for every data source
@dataclass(frozen=True)
class GazeSample:
    #timestamp in microseconds
    timestamp_us: int
    left: EyeData
    right: EyeData

    def gaze_point(self) -> tuple[float, float] | None:
        #collect gaze points of valid eyes only

        points = [(e.gaze_x, e.gaze_y)
                  for e in (self.left, self.right)
                  if e.valid and e.gaze_x is not None and e.gaze_y is not None]
        if not points:
            #no valid eye, e.g. during a blink
            return None
        
        x = sum(p[0] for p in points) / len(points)
        y = sum(p[1] for p in points) / len(points)
        return (x, y)
