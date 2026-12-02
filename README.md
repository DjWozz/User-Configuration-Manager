# User-Configuration-Manager
A User Configuration Manager in Python: a command-line application for managing user configurations (like theme, language or notifications),. Every change made is added to a JSON file, so it persists when the application is closed 

## Features

- Add, update, delete, and view settings from a simple menu
- Settings are saved automatically after every change
- Input is cleaned up (whitespace trimmed, case-insensitive keys)
- Blank names are not accepted, and duplicates and missing settings are handled with clear messages
- Falls back to default settings if the file is missing or corrupted

## Requirements

- Python 3.8 or newer (no external packages needed)

## How to run

```bash
python user_configuration_manager.py
```

The first run creates `settings.json` in the same folder, starting from the default settings.

## Example session

```text
--- User Configuration Manager ---
1. Add a setting
2. Update a setting
3. Delete a setting
4. View all settings
5. Exit
Choose an option (1-5): 1
Enter a setting to add: "language"
Enter a value: "english"
Setting 'language' added with value 'english' successfully!
```

## How it works

- Settings are stored as key-value pairs in a Python dictionary.
- `load_settings()` reads `settings.json` at startup, and
  `save_settings()` writes it after each change.
- The editing functions return messages instead of printing, which keeps
  the logic separate from the menu and makes it easy to test.

## Running the tests

```bash
pip install pytest
pytest
```

## Credits

Based on the first freeCodeCamp Python certification project.

**What I added:**
- JSON persistence (load and save)
- Input cleaning and blank-input validation
- Docstrings and consistent messages
- [Tests, once you've written them]

## Possible future improvements

- Confirmation before deleting
- A "reset to defaults" option
- [Anything else you'd like to try]
