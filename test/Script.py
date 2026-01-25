from pathlib import Path

current_dir = Path(__file__).parent  # directory containing the script
script_name = Path(__file__).name    # Script.py

print(f"Current working directory: {current_dir}")

for filepath in current_dir.iterdir():
    if filepath.name == script_name:
        continue

    print(f"Found file: {filepath.name}")

    if filepath.is_file():
        content = filepath.read_text(encoding='utf-8')
        print(f"Content of {filepath.name}:\n{content}")
