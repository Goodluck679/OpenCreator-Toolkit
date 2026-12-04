
import tempfile
import unittest
from pathlib import Path

from production_plan import (
    create_production_plan,
    export_production_plan
)


class TestProductionPlan(unittest.TestCase):

    def setUp(self):
        self.scenes = [
            {
                "scene_number": 1,
                "narration": "The economy is changing.",
                "visual_description": "A busy city.",
                "visual_prompt": "An illustrated economic city."
            },
            {
                "scene_number": 2,
                "narration": "Prices are increasing.",
                "visual_description": "A grocery store.",
                "visual_prompt": "A shopper examining prices."
            }
        ]

    def test_create_plan(self):
        plan = create_production_plan(
            "Understanding the Economy",
            self.scenes
        )

        self.assertEqual(
            plan["title"], "Understanding the Economy"
        )
        self.assertEqual(plan["total_scenes"], 2)

    def test_empty_title(self):
        with self.assertRaises(ValueError):
            create_production_plan("", self.scenes)

    def test_invalid_scenes(self):
        with self.assertRaises(TypeError):
            create_production_plan("Test Video", "invalid")

    def test_export_markdown(self):
        plan = create_production_plan(
            "Understanding the Economy",
            self.scenes
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "production_plan.md"

            result = export_production_plan(plan, output)

            self.assertTrue(result.exists())

            content = output.read_text(encoding="utf-8")

            self.assertIn("# Understanding the Economy", content)
            self.assertIn("The economy is changing.", content)
            self.assertIn("An illustrated economic city.", content)


if __name__ == "__main__":
    unittest.main()
  
