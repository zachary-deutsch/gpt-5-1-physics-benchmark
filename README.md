# GPT-5.1 Mechanics & E&M Benchmark

A small benchmark harness for testing answer consistency on mechanics and electricity/magnetism multiple-choice questions using GPT-5.1 image input.

## Repository layout

- data/images/: PNG question images
- data/results/: Collected response summaries
- tester.py: Runs repeated samples for a single image and prints letter counts

## Setup

1) Create and activate a virtual environment.

```bash
python -m venv .venv
source .venv/bin/activate
```

2) Install dependencies.

```bash
pip install -r requirements.txt
```

3) Provide your API key.

```bash
export OPENAI_API_KEY=your_key_here
```

Optionally, create a .env file in the repo root with:

```
OPENAI_API_KEY=your_key_here
```

## Usage

Edit the image path in tester.py (image_path) to point at a question image under data/images/.

Run:

```bash
python tester.py
```

The script prints the raw responses and a summary of letter counts over 100 runs.

## Notes

- API keys must never be committed. The .gitignore covers common secret files.
- To add new images, drop them into data/images/ and reference them in tester.py.
