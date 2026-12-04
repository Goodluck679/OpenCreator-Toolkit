
from pathlib import Path

from main import create_storyboard, export_storyboard
from visual_prompts import add_visual_prompt, export_visual_prompts
from production_plan import create_production_plan, export_production_plan


def build_example(output_dir="output"):
    """Demonstrate a complete script-to-production workflow."""

    script = """
A young creator sits at a desk, staring at a blank video timeline.

They break their script into scenes and begin planning the visuals.

Each scene receives a visual prompt, turning the script into a production-ready plan.
"""

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # 1. Turn the script into a storyboard.
    scenes = create_storyboard(script)

    # 2. Add a visual prompt to each scene.
    prompts = [
        "A young creator sitting at a desk, looking at an empty video timeline.",
        "Close-up of a script being divided into separate scenes on a computer.",
        "A completed video production plan displayed beside a storyboard."
    ]

    for scene, prompt in zip(scenes, prompts):
        add_visual_prompt(
            scenes,
            scene["scene_number"],
            prompt
        )

    # 3. Export the storyboard and visual prompts.
    storyboard_file = output_path / "storyboard.json"
    prompts_file = output_path / "visual_prompts.json"

    export_storyboard(scenes, str(storyboard_file))
    export_visual_prompts(scenes, str(prompts_file))

    # 4. Create and export the production plan.
    plan = create_production_plan(
        title="Complete Creator Workflow Example",
        scenes=scenes
    )

    plan_file = output_path / "production_plan.md"
    export_production_plan(plan, str(plan_file))

    return {
        "scenes": scenes,
        "plan": plan,
        "files": [
            storyboard_file,
            prompts_file,
            plan_file
        ]
    }


def main():
    result = build_example()

    print("Example workflow completed!")
    print(f"Total scenes: {len(result['scenes'])}")
    print("Generated files:")

    for file_path in result["files"]:
        print(f"- {file_path}")


if __name__ == "__main__":
    main()
  
