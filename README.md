# PY Smart Text Searcher

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.x](https://img.shields.io/badge/Python-3.x-3776AB.svg)](https://www.python.org/)
[![CI](https://github.com/webkolog/py-smart-text-searcher/actions/workflows/python-tests.yml/badge.svg)](https://github.com/webkolog/py-smart-text-searcher/actions)
[![Latest Stable Version](https://img.shields.io/github/v/release/webkolog/py-smart-text-searcher?color=blue)](https://github.com/webkolog/py-smart-text-searcher/releases)
[![Total Downloads](https://img.shields.io/github/downloads/webkolog/py-smart-text-searcher/total.svg)](https://github.com/webkolog/py-smart-text-searcher/releases)

**Version:** 1.0

**Created Date:** 2026-12-25

**Last Updated:** 2026-12-25

**Compatibility:** Python 3.x

**Created By:** Ali Candan ([@webkolog](https://github.com/webkolog))

**Website:** [http://webkolog.net](http://webkolog.net)

**Copyright:** (c) 2026 Ali Candan

**License:** MIT License ([http://mit-license.org](http://mit-license.org))

**PY Smart Text Searcher** is a lightweight Python command-line utility that searches a text file for a given word or phrase using case-insensitive matching and prints every matching line along with its 1-based line number.

## Installation

Clone the repository and navigate to the project directory:

```bash
git clone https://github.com/webkolog/py-smart-text-searcher.git
cd py-smart-text-searcher

```

No third-party packages are required; the script runs with the Python standard library alone.

## Usage

Run `py-smart-text-searcher.py` from your terminal:

```bash
python py-smart-text-searcher.py

```

When prompted, enter the target file path and the search word or phrase:

```text
File name: sample.txt
Search word: python

```

### How It Works

1. Reads the target file line by line inside a `with open(note) as f:` context manager.
2. Iterates through lines with `enumerate(lines)` so line numbers start at `1` (`i + 1`).
3. Converts both the search term and each line with `.lower()` for case-insensitive substring matching.
4. Strips leading and trailing whitespace with `.strip()` when printing `[Line N] <matched line>`.

## Example Usages

### Basic Word Search

Given a file named `notes.txt`:

```text
First line of notes.
Python makes text processing easy.
Another line without the target.
Learning PYTHON step by step.

```

Running the script:

```bash
python py-smart-text-searcher.py

```

Input and output:

```text
File name: notes.txt
Search word: python
[Line 2] Python makes text processing easy.
[Line 4] Learning PYTHON step by step.

```

### Searching for a Substring or Phrase

You can search for partial words or multi-word phrases supported by `in`:

```text
File name: notes.txt
Search word: text processing
[Line 2] Python makes text processing easy.

```

### Searching a File in a Subdirectory

Provide a relative or full path at the `File name:` prompt:

```text
File name: logs/app.log
Search word: timeout

```

## Error Handling

The current script does not catch file, encoding, or input exceptions explicitly:

* **Missing file:** Raises `FileNotFoundError` if the file path does not exist.
* **Permission issue:** Raises `PermissionError` if the file cannot be read.
* **Encoding mismatch:** Uses the system default encoding in `open(note)`. Pass `encoding="utf-8"` if you work with non-ASCII text files across platforms.

## Dependencies

This script uses only the **Python Standard Library** (`input()`, `open()`, `enumerate()`, `str.lower()`, `str.strip()`). No external dependencies are required.

## License

This **PY Smart Text Searcher** script is open-source software licensed under the [MIT license](https://mit-license.org/).

## Contributing

Contributions are welcome! If you find any bugs or have suggestions for improvements, please `feel free to open an issue or submit a pull request on the GitHub repository.`

## Support

For any questions or support regarding **PY Smart Text Searcher**, you can refer to the project's GitHub repository or contact the author.
