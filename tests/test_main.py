
import unittest

from main import create_storyboard


class TestStoryboard(unittest.TestCase):

    def test_single_scene(self):
        script = "Welcome to OpenCreator Toolkit."

        scenes = create_storyboard(script)

        self.assertEqual(len(scenes), 1)
        self.assertEqual(scenes[0]["scene_number"], 1)
        self.assertEqual(
            scenes[0]["narration"],
            script
        )

    def test_multiple_scenes(self):
        script = (
            "First scene.\n\n"
            "Second scene.\n\n"
            "Third scene."
        )

        scenes = create_storyboard(script)

        self.assertEqual(len(scenes), 3)

    def test_empty_script(self):
        scenes = create_storyboard("")

        self.assertEqual(len(scenes), 0)

    def test_visual_fields_exist(self):
        scenes = create_storyboard("Test scene.")

        self.assertIn("visual_description", scenes[0])
        self.assertIn("visual_prompt", scenes[0])


if __name__ == "__main__":
    unittest.main()
  
