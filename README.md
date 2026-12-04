# OpenCreator Toolkit

An open-source Python toolkit for organizing video production workflows.

OpenCreator Toolkit helps independent creators turn video scripts into structured storyboards, manage AI visual prompts, and export production plans.

## Features

- Convert scripts into storyboard scenes.
- Organize narration by scene.
- Add AI visual prompts to individual scenes.
- Store visual descriptions.
- Export storyboards as JSON.
- Export complete production plans as Markdown.
- Command-line interface.
- Automated unit tests.

## Project Structure

```text
OpenCreator-Toolkit/
├── .github/
│   └── workflows/
├── tests/
├── main.py
├── visual_prompts.py
├── production_plan.py
├── requirements.txt
├── CONTRIBUTING.md
└── README.md
```

## Requirements

- Python 3.10 or newer.
- No external Python dependencies currently required.

## Installation

Clone the repository:

```bash
git clone https://github.com/Goodluck679/OpenCreator-Toolkit.git
```

Enter the project directory:

```bash
cd OpenCreator-Toolkit
```

## Usage

### Create a storyboard

```python
from main import create_storyboard

script = """
Welcome to our video.

Today we explore the economy.
"""

scenes = create_storyboard(script)

print(scenes)
```

### Add a visual prompt

```python
from visual_prompts import add_visual_prompt

add_visual_prompt(
    scenes,
    1,
    "An illustrated city showing economic activity."
)
```

### Create a production plan

```python
from production_plan import create_production_plan
from production_plan import export_production_plan

plan = create_production_plan(
    "Understanding the Economy",
    scenes
)

export_production_plan(plan, "production_plan.md")
```

## Running Tests

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

## Contributing

Contributions, bug reports, feature suggestions, and documentation improvements are welcome.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a pull request.

## License

This project is licensed under the MIT License.
