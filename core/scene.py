from dataclasses import dataclass
from moviepy import VideoFileClip, TextClip, AudioFileClip, VideoClip, AudioArrayClip
from core.timeline import TrackItem
import soundfile as sf
import numpy as np

@dataclass
class SceneClip(TrackItem):
    path : str
    

    def to_moviepy(self):
        return(
            VideoFileClip(self.path)
            .set_start(self.start)
            .set_duration(self.duration))

class ProceduralSceneClip(SceneClip):
    def __init__(self, generator, start=0, duration=5):
        self.generator = generator  # object with make_frame(t)
        self.start = start
        self.duration = duration

    def get_audio_events(self):
        return self.generator.get_audio_events()

    def to_moviepy(self):
        clip = VideoClip(
            frame_function=self.generator.make_frame,
            duration=self.duration
        )
        return clip.with_start(self.start)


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
        # 🔥 lecture SAFE du wav (pas MoviePy)
        data, samplerate = sf.read(self.path, always_2d=True)

        real_duration = data.shape[0] / samplerate
        final_duration = real_duration
        if self.duration is not None:
            final_duration = min(self.duration, real_duration)

        # découpe samples
        n_samples = int(final_duration * samplerate)
        data = data[:n_samples]

        # création clip mémoire
        clip = AudioArrayClip(data, fps=samplerate)

        clip = clip.with_start(self.start)
        clip = clip.with_duration(final_duration)

        if self.volume != 1.0:
            clip = clip.volumex(self.volume)

        return clip

