
import tempfile
import unittest
from pathlib import Path

from examples.complete_workflow import build_example


class TestCompleteWorkflow(unittest.TestCase):

    def test_complete_workflow(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            result = build_example(temp_dir)

            # Check storyboard creation
            self.assertEqual(len(result["scenes"]), 3)

            # Check visual prompts
            for scene in result["scenes"]:
                self.assertTrue(scene["visual_prompt"])

            # Check production plan
            self.assertEqual(
                result["plan"]["total_scenes"], 3
            )

            # Check exported files
            self.assertEqual(len(result["files"]), 3)

            for file_path in result["files"]:
                self.assertTrue(Path(file_path).exists())

    def test_exported_files_are_not_empty(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            result = build_example(temp_dir)

            for file_path in result["files"]:
                self.assertGreater(
                    Path(file_path).stat().st_size, 0
                )


if __name__ == "__main__":
    unittest.main()
      
