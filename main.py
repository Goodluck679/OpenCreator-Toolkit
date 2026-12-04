
import json
import re


def create_storyboard(script):
    """Convert a video script into an organized storyboard."""

    paragraphs = [
        paragraph.strip()
        for paragraph in re.split(r"\n\s*\n", script)
        if paragraph.strip()
    ]

    scenes = []

    for number, paragraph in enumerate(paragraphs, start=1):
        scenes.append({
            "scene_number": number,
            "narration": paragraph,
            "visual_description": "",
            "visual_prompt": ""
        })

    return scenes


def export_storyboard(scenes, filename="storyboard.json"):
    """Export storyboard scenes to a JSON file."""

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(scenes, file, indent=4, ensure_ascii=False)

    print(f"Storyboard exported to {filename}")


def main():
    print("OpenCreator Toolkit")
    print("-------------------")

    print("Paste your script below.")
    print("Separate each scene with a blank line.")
    print("Type END on a new line when finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    script = "\n".join(lines)

    scenes = create_storyboard(script)

    export_storyboard(scenes)

    print(f"\nSuccessfully created {len(scenes)} scenes!")


if __name__ == "__main__":
    main()
  
