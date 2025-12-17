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
    margin: tuple = (0,200)
    fontsize: int = 48
    color: str = "#FFFFFF4E"
    resolution: tuple = (1080, 1920)
    stroke_color: str = None
    stroke_width: int = 0
    text_align = "center"
    vertical_align: str = "top"
    def to_moviepy(self):
        return(
            TextClip(
                text = self.text,
                font_size=self.fontsize,
                color=self.color,
                method='caption',
                margin = self.margin,
                size=self.resolution,
                transparent=True,
                font=self.font,
                text_align = self.text_align,
                vertical_align = self.vertical_align,
                stroke_color=self.stroke_color,
                stroke_width=self.stroke_width,)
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