
from pathlib import Path


def create_production_plan(title, scenes):
    """Create an organized video production plan."""

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Video title cannot be empty.")

    if not isinstance(scenes, list):
        raise TypeError("Scenes must be a list.")

    plan_scenes = []

    for scene in scenes:
        if not isinstance(scene, dict):
            raise TypeError("Each scene must be a dictionary.")

        plan_scenes.append({
            "scene_number": scene.get("scene_number"),
            "narration": scene.get("narration", ""),
            "visual_description": scene.get(
                "visual_description", ""
            ),
            "visual_prompt": scene.get("visual_prompt", "")
        })

    return {
        "title": title.strip(),
        "total_scenes": len(plan_scenes),
        "scenes": plan_scenes
    }


def export_production_plan(plan, filename="production_plan.md"):
    """Export a production plan as a Markdown document."""

    if not isinstance(plan, dict):
        raise TypeError("Plan must be a dictionary.")

    if not isinstance(plan.get("title"), str):
        raise ValueError("Plan must contain a valid title.")

    if not isinstance(plan.get("scenes"), list):
        raise ValueError("Plan must contain a scenes list.")

    lines = [
        f"# {plan['title']}",
        "",
        f"**Total scenes:** {len(plan['scenes'])}",
        "",
        "---",
        ""
    ]

    for scene in plan["scenes"]:
        lines.extend([
            f"## Scene {scene['scene_number']}",
            "",
            "### Narration",
            "",
            scene["narration"],
            "",
            "### Visual Description",
            "",
            scene["visual_description"],
            "",
            "### AI Visual Prompt",
            "",
            scene["visual_prompt"],
            "",
            "---",
            ""
        ])

    output_path = Path(filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_path.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    return output_path
  
