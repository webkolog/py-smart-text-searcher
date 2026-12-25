import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "py-smart-text-searcher.py"


class TestSmartTextSearcher(unittest.TestCase):
    def run_script(self, file_name: str, search_word: str) -> subprocess.CompletedProcess:
        user_input = f"{file_name}\n{search_word}\n"
        return subprocess.run(
            [sys.executable, str(SCRIPT_PATH)],
            input=user_input,
            text=True,
            capture_output=True,
            cwd=REPO_ROOT,
            check=False,
        )

    def test_case_insensitive_matches_with_line_numbers(self) -> None:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False) as tmp:
            tmp.write(
                "First line\n"
                "Python makes text processing easy.\n"
                "Nothing relevant here.\n"
                "Learning PYTHON step by step.\n"
            )
            tmp_path = tmp.name

        try:
            result = self.run_script(tmp_path, "python")
            self.assertEqual(result.returncode, 0, msg=result.stderr)
            self.assertIn("[Line 2] Python makes text processing easy.", result.stdout)
            self.assertIn("[Line 4] Learning PYTHON step by step.", result.stdout)
            self.assertNotIn("[Line 1]", result.stdout)
            self.assertNotIn("[Line 3]", result.stdout)
        finally:
            Path(tmp_path).unlink(missing_ok=True)

    def test_phrase_match(self) -> None:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False) as tmp:
            tmp.write("Alpha beta gamma\nSmart Text Searcher demo\n")
            tmp_path = tmp.name

        try:
            result = self.run_script(tmp_path, "text searcher")
            self.assertEqual(result.returncode, 0, msg=result.stderr)
            self.assertIn("[Line 2] Smart Text Searcher demo", result.stdout)
        finally:
            Path(tmp_path).unlink(missing_ok=True)

    def test_missing_file_returns_non_zero(self) -> None:
        result = self.run_script("non_existent_file_12345.txt", "test")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("FileNotFoundError", result.stderr)


if __name__ == "__main__":
    unittest.main()
