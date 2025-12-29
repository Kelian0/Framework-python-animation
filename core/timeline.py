from dataclasses import dataclass
from typing import Optional

@dataclass
class TrackItem:
    start: float
    duration: Optional[float] 

    def to_moviepy(self):
        raise NotImplementedError


class Timeline:
    def __init__(self):
        self.video_items = []         # type: list[TrackItem]
        self.audio_items = []         # type: list[TrackItem]
    
    def add_video(self, item: TrackItem):
        self.video_items.append(item)

    def add_audio(self, item: TrackItem):
        self.audio_items.append(item)