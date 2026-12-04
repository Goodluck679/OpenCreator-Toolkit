import argparse
import json
from pathlib import Path
import re


def create_storyboard(script):
    """Convert a video script into organized storyboard scenes."""

    if not isinstance(script, str):
        raise TypeError("Script must be a string.")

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

    if not isinstance(scenes, list):
        raise TypeError("Scenes must be provided as a list.")

    output_path = Path(filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(
        json.dumps(scenes, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Create a storyboard from a video script."
    )

    parser.add_argument(
        "-i", "--input",
        help="Path to a text file containing your script."
    )

    parser.add_argument(
        "-o", "--output",
        default="storyboard.json",
        help="Output JSON filename."
    )

    args = parser.parse_args()

    if args.input:
        try:
            script = Path(args.input).read_text(encoding="utf-8")
        except OSError as error:
            parser.error(f"Could not read input file: {error}")
    else:
        print("OpenCreator Toolkit")
        print("-------------------")
        print("Paste your script below.")
        print("Separate scenes with a blank line.")
        print("Type END on a new line when finished.\n")

        lines = []

        try:
            while True:
                line = input()
                if line.strip() == "END":
                    break
                lines.append(line)
        except EOFError:
            pass

        script = "\n".join(lines)

    try:
        scenes = create_storyboard(script)
        output_path = export_storyboard(scenes, args.output)
    except (TypeError, OSError, ValueError) as error:
        parser.error(str(error))

    print(f"\nSuccessfully created {len(scenes)} scenes!")
    print(f"Storyboard saved to: {output_path}")


if __name__ == "__main__":
    main()
        
