from core.timeline import Timeline
from core.scene import SceneClip, AudioClipItem, TextClipItem   
from video.compose import Composer


def main():
    timeline = Timeline()
    
    # timeline.add_video(SceneClip(
    #     path="raw/video/...",
    #     start=0,
    #     duration=10
    #     ))

    # timeline.add_audio("raw/audio/...")

    timeline.add_video(TextClipItem(
        text="...",
        position=("center", "bottom"),
        fontsize=48,
        color="white",
        start=0,
        duration=2
        ))

    composer = Composer(timeline)
    composer.render("renders/output.mp4")

    pass


if __name__ == "__main__":
    main()