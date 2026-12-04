import json
import tempfile
import unittest
from pathlib import Path

from main import create_storyboard, export_storyboard


class TestStoryboard(unittest.TestCase):

    def test_create_multiple_scenes(self):
        script = "First paragraph.\n\nSecond paragraph."

        scenes = create_storyboard(script)

        self.assertEqual(len(scenes), 2)
        self.assertEqual(scenes[0]["scene_number"], 1)
        self.assertEqual(scenes[1]["scene_number"], 2)

    def test_empty_script(self):
        self.assertEqual(create_storyboard(""), [])

    def test_invalid_script(self):
        with self.assertRaises(TypeError):
            create_storyboard(123)

    def test_export_json(self):
        scenes = create_storyboard("Test narration.")

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "storyboard.json"

            result = export_storyboard(scenes, output)

            self.assertTrue(result.exists())

            data = json.loads(output.read_text(encoding="utf-8"))

            self.assertEqual(data[0]["narration"], "Test narration.")

    def test_create_output_directory(self):
        scenes = create_storyboard("Test scene.")

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "new_folder" / "storyboard.json"

            export_storyboard(scenes, output)

            self.assertTrue(output.exists())


if __name__ == "__main__":
    unittest.main()
    
