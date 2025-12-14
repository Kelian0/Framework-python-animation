from moviepy import CompositeVideoClip, CompositeAudioClip

class Composer:
    def __init__(self, timeline, resolution=(1920, 1080)):
        self.timeline = timeline
        self.resolution = resolution
    
    def render(self, output_path: str, fps=60):
        video_clips = [item.to_moviepy().resized(self.resolution) for item in self.timeline.video_items]
        audio_clips = [item.to_moviepy() for item in self.timeline.audio_items]
        
        final_video = CompositeVideoClip(video_clips)
        # final_audio = CompositeAudioClip(audio_clips)

        final_video.write_videofile(output_path, fps=fps)