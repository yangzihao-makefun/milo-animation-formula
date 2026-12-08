import os

# Gate is 1000 characters: lock block + workflow + settings + scenes, trimmed
# from a 1214-character draft by cutting adjectives, never the settings.
ENTRY = (
    "MILO LOCK - paste into every prompt, never paraphrase: 'Milo, small "
    "round orange tabby, cream muzzle/chest/paws, torn left ear tip, teal "
    "collar, brass bell, amber eyes; 2D storybook gouache, rain-blue "
    "palette, lantern amber the only warm light, ink outlines, film grain.' "
    "Workflow: 1) 3 keyframes/scene from one character sheet, seed 42, "
    "style 0.75; keep the frame matching ear/collar/bell. 2) "
    "Image-to-video 5s, 24fps, motion 0.35, camera locked; first frame = "
    "this keyframe, last = next scene's, so cuts can't drift. 3) Upscale "
    "1080x1920, grain 0.2, no text/props. Sound: rain -18dB throughout, "
    "one bell tinkle per scene change, same 4-note piano motif only when "
    "the lantern glows. Scenes: S1 rainy "
    "street, Milo shakes a paw, spots the unlit lantern; S2 under dripping "
    "awnings, his bell answers a distant chime; S3 puddle shows it lit, "
    "Milo noses the real one; S4 it flares amber, rain turns gold, Milo "
    "curls beneath, bell stills. QC ear/collar/palette/light; regenerate, "
    "never patch in edit."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
