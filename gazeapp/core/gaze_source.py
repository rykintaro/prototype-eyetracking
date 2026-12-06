from abc import ABC, abstractmethod
from typing import Callable

from gazeapp.core.gaze_sample import GazeSample


#function that receives every new sample
SampleCallback = Callable[[GazeSample], None]


class GazeSource(ABC):

    #name shown in the UI, e.g. "Mouse (simulated)"
    @property
    @abstractmethod
    def name(self) -> str: ...

    #start delivering samples, on_sample is called for every new sample
    @abstractmethod
    def start(self, on_sample: SampleCallback) -> None: ...

    #stop delivering samples
    @abstractmethod
    def stop(self) -> None: ...