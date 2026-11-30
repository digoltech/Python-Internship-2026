import tempfile
import unittest
from pathlib import Path

from organizer import apply_moves, category_for, plan_moves


class OrganizerTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.folder = Path(self.temporary_directory.name)

    def tearDown(self):
        self.temporary_directory.cleanup()

    def test_category_is_case_insensitive_and_has_fallback(self):
        self.assertEqual(category_for(Path("photo.PNG")), "Images")
        self.assertEqual(category_for(Path("unknown.filetype")), "Other")

    def test_plan_is_preview_only_and_ignores_subfolders(self):
        source = self.folder / "notes.pdf"
        source.write_text("sample", encoding="utf-8")
        subfolder = self.folder / "nested"
        subfolder.mkdir()
        (subfolder / "inside.png").write_text("nested", encoding="utf-8")

        moves = plan_moves(self.folder)

        self.assertEqual(len(moves), 1)
        self.assertEqual(moves[0][0], source)
        self.assertEqual(moves[0][1].relative_to(self.folder), Path("Organized/Documents/notes.pdf"))
        self.assertTrue(source.exists())
        self.assertFalse((self.folder / "Organized").exists())

    def test_existing_destination_gets_unique_name(self):
        source = self.folder / "photo.png"
        source.write_text("new", encoding="utf-8")
        destination = self.folder / "Organized" / "Images"
        destination.mkdir(parents=True)
        (destination / "photo.png").write_text("existing", encoding="utf-8")

        moves = plan_moves(self.folder)

        self.assertEqual(moves[0][1].name, "photo_1.png")

    def test_apply_moves_file_and_preserves_existing_destination(self):
        source = self.folder / "photo.png"
        source.write_text("new", encoding="utf-8")
        destination = self.folder / "Organized" / "Images"
        destination.mkdir(parents=True)
        existing_file = destination / "photo.png"
        existing_file.write_text("existing", encoding="utf-8")

        errors = apply_moves(plan_moves(self.folder))

        self.assertEqual(errors, [])
        self.assertFalse(source.exists())
        self.assertEqual(existing_file.read_text(encoding="utf-8"), "existing")
        self.assertEqual(
            (destination / "photo_1.png").read_text(encoding="utf-8"),
            "new",
        )

    def test_missing_folder_is_rejected(self):
        with self.assertRaises(FileNotFoundError):
            plan_moves(self.folder / "missing")


if __name__ == "__main__":
    unittest.main()
