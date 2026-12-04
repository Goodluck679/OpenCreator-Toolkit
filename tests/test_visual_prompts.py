
import json
import tempfile
import unittest
from pathlib import Path

from visual_prompts import (
    add_visual_prompt,
    get_visual_prompts,
    export_visual_prompts
)


class TestVisualPrompts(unittest.TestCase):

    def setUp(self):
        self.scenes = [
            {
                "scene_number": 1,
                "narration": "The economy is changing.",
                "visual_description": "",
                "visual_prompt": ""
            },
            {
                "scene_number": 2,
                "narration": "Prices are increasing.",
                "visual_description": "",
                "visual_prompt": ""
            }
        ]

    def test_add_visual_prompt(self):
        scene = add_visual_prompt(
            self.scenes, 1, "A busy marketplace."
        )

        self.assertEqual(
            scene["visual_prompt"], "A busy marketplace."
        )

    def test_add_prompt_with_description(self):
        scene = add_visual_prompt(
            self.scenes,
            2,
            "An expensive grocery store.",
            "A shopper looking at rising prices."
        )

        self.assertEqual(
            scene["visual_description"],
            "A shopper looking at rising prices."
        )

    def test_empty_prompt(self):
        with self.assertRaises(ValueError):
            add_visual_prompt(self.scenes, 1, " ")

    def test_missing_scene(self):
        with self.assertRaises(ValueError):
            add_visual_prompt(self.scenes, 99, "A city.")

    def test_get_visual_prompts(self):
        add_visual_prompt(self.scenes, 1, "A busy marketplace.")

        prompts = get_visual_prompts(self.scenes)

        self.assertEqual(len(prompts), 1)
        self.assertEqual(prompts[0]["scene_number"], 1)

    def test_export_visual_prompts(self):
        add_visual_prompt(self.scenes, 1, "A busy marketplace.")

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "prompts.json"

            result = export_visual_prompts(self.scenes, output)

            self.assertTrue(result.exists())

            data = json.loads(
                output.read_text(encoding="utf-8")
            )

            self.assertEqual(len(data), 1)
            self.assertEqual(
                data[0]["visual_prompt"],
                "A busy marketplace."
            )


if __name__ == "__main__":
    unittest.main()
  
