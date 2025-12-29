from moviepy import CompositeVideoClip, CompositeAudioClip, VideoFileClip
from core.scene import AudioClipItem


class Composer:
    def __init__(self, timeline, resolution=(1080, 1920)):
        self.timeline = timeline
        self.resolution = resolution
        self.audio_library = {
            "hit": "assets/audio/fx/hitHurt.wav",
            "explode": "assets/audio/fx/explosion.wav"
            }   
    

    def build_audio(self):
        audio_clips = []

        for video_item in self.timeline.video_items:
            if hasattr(video_item, "get_audio_events"):
                events = video_item.get_audio_events()

                for t, name in events:
                    audio_clips.append(
                        AudioClipItem(
                            path=self.audio_library[name],
                            start=video_item.start + t,
                            duration=None
                        ).to_moviepy()
                    )

        return audio_clips



    def render(self, output_path: str, fps=60):
        # --- ÉTAPE 1 : Rendu Visuel (Sans Audio) ---
        
        video_clips = [
            item.to_moviepy().resized(self.resolution)
            for item in self.timeline.video_items
        ]
        
        # Création du composite en mémoire
        visual_comp = CompositeVideoClip(video_clips)
        
        # Définition du nom du fichier intermédiaire
        # On insère "_no_audio" avant l'extension .mp4
        temp_video_path = output_path.replace(".mp4", "_Without_Audio_.mp4")
        
        print(f"Génération de la vidéo sans son : {temp_video_path}")
        
        # On écrit le fichier. Important : audio=False pour ne pas créer de piste vide inutile
        visual_comp.write_videofile(temp_video_path, fps=fps, audio=False)
        
        # On libère la mémoire du composite visuel initial
        visual_comp.close() 

        # --- ÉTAPE 2 : Préparation de l'Audio ---
        
        audio_clips = []
        for item in self.timeline.audio_items:
            audio_clips.append(item.to_moviepy())

        audio_clips.extend(self.build_audio())


        final_audio = None

        clip_from_file = VideoFileClip(temp_video_path)

        final_output = clip_from_file

        if audio_clips:
            final_audio = CompositeAudioClip(audio_clips)

            final_audio = final_audio.with_duration(clip_from_file.duration)
            final_audio = final_audio.with_fps(44100)

            final_output = clip_from_file.with_audio(final_audio)

        print(f"Génération du rendu final avec son : {output_path}")

        final_output.write_videofile(
            output_path,
            fps=fps,
            audio_codec="aac"
        )

        clip_from_file.close()
