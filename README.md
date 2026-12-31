# log-parser
Log-Parser parses log files and prints log-level counts.

## Requirements
Python>=3.12

## Setup
Windows users to see "Scripts" line.
```bash
git clone https://github.com/dakshror8/log-parser.git
cd log-parser
python3 -m venv .venv && source .venv/bin/activate  # Linux/macOS
# source .venv/Scripts/activate # Windows (Git Bash)
python -m pip install -e ".[dev]"
```

## Usage
```bash
logcount sample.log
```

Output:
```
{'INFO': 3, 'ERROR': 2, 'WARNING': 1}
```

"How a log line is read:"
The first word is treated as the level, and blank lines are ignored. It doesn't check whether the word is a real level, so hello world counts hello.

## Tests
```bash
python -m pytest
```