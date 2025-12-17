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
        text="@Vertex_py",
        fontsize=40,
        vertical_align="center",
        start=0,
        duration=1
        ))
    
    timeline.add_video(TextClipItem(
        text="FOLLOW FOR MORE",
        fontsize=80,
        vertical_align="bottom",
        stroke_color="#FF0000FF",
        stroke_width=5,
        start=0,
        duration=2
        ))

    composer = Composer(timeline)
    composer.render("renders/finals/output.mp4")

    pass


if __name__ == "__main__":
    main()