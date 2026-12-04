
import json
from pathlib import Path


def add_visual_prompt(scenes, scene_number, prompt, description=None):
    """Add an AI visual prompt to an existing storyboard scene."""

    if not isinstance(scenes, list):
        raise TypeError("Scenes must be a list.")

    if not isinstance(scene_number, int) or isinstance(scene_number, bool):
        raise TypeError("Scene number must be an integer.")

    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Visual prompt cannot be empty.")

    for scene in scenes:
        if scene.get("scene_number") == scene_number:
            scene["visual_prompt"] = prompt.strip()

            if description is not None:
                if not isinstance(description, str):
                    raise TypeError("Description must be a string.")

                scene["visual_description"] = description.strip()

            return scene

    raise ValueError(f"Scene {scene_number} was not found.")


def get_visual_prompts(scenes):
    """Retrieve all scenes that contain visual prompts."""

    if not isinstance(scenes, list):
        raise TypeError("Scenes must be a list.")

    return [
        {
            "scene_number": scene["scene_number"],
            "narration": scene.get("narration", ""),
            "visual_description": scene.get("visual_description", ""),
            "visual_prompt": scene.get("visual_prompt", "")
        }
        for scene in scenes
        if scene.get("visual_prompt", "").strip()
    ]


def export_visual_prompts(scenes, filename="visual_prompts.json"):
    """Export organized visual prompts to a JSON file."""

    prompts = get_visual_prompts(scenes)

    output_path = Path(filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(
        json.dumps(prompts, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    return output_path
  
