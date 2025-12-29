from core.timeline import Timeline
from core.scene import SceneClip, AudioClipItem, TextClipItem, ProceduralSceneClip
from video.compose import Composer
from engines.pygame.pygame_scene import BallArcScene
from core.make_scene import PygameSceneClip

def main():
    timeline = Timeline()
    
    pygame_clip = PygameSceneClip(
        scene_cls=BallArcScene,
        fps=60,
        resolution=(1080, 1920),
        nb_arcs=6,
        seed=100
    )

    timeline.add_video(ProceduralSceneClip(
        generator=pygame_clip,
        start=0,
        duration=50
    ))


    timeline.add_video(TextClipItem(
        text="@Vertex_py",
        fontsize=40,
        vertical_align="center",
        start=0,
        duration=50
        ))
    
    timeline.add_video(TextClipItem(
        text="FOLLOW FOR MORE",
        fontsize=80,
        color="#FFFFFFFF",
        vertical_align="bottom",
        start=0,
        duration=50
        ))
    
    timeline.add_audio(AudioClipItem(
        path="assets/audio/music/game-8-bit-399898.mp3",
        start=0,
        duration=50
        ))

    composer = Composer(timeline)
    composer.render("renders/finals/output.mp4")
    pass


if __name__ == "__main__":
    main()