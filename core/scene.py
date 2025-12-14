from dataclasses import dataclass
from moviepy import VideoFileClip, TextClip, AudioFileClip
from core.timeline import TrackItem


@dataclass
class SceneClip(TrackItem):
    path : str

    def to_moviepy(self):
        return(
            VideoFileClip(self.path)
            .set_start(self.start)
            .set_duration(self.duration))
    
@dataclass
class TextClipItem(TrackItem):
    text: str
    font: str = "assets/fonts/Oswald-Medium.ttf"
    position: tuple = ("center","center")
    fontsize: int = 48
    color: str = "white"

    def to_moviepy(self):
        return(
            TextClip(
                text = self.text,
                font_size=self.fontsize,
                color=self.color,
                font=self.font,)
            .with_position(self.position)
            .with_start(self.start)
            .with_duration(self.duration))
    
@dataclass
class AudioClipItem(TrackItem):
    path: str
    volume: float = 1.0

    def to_moviepy(self):
        return(
            AudioFileClip(self.path)
            .volumex(self.volume)
            .set_start(self.start)
            .set_duration(self.duration))