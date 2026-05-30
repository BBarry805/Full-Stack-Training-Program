# Full-Stack Training Program

90-day full-stack and AI engineering training repo. Daily exercises live under `week-01/`, with shared helpers in `week-01/utils.py`.

## Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) running locally (`ollama serve`)
- At least one model pulled, for example:

```bash
ollama pull qwen2.5-coder:7b
# optional default used by ask_ollama:
ollama pull qwen3.6:27b
```

Optional: `pip install httpx` for faster HTTP calls. If `httpx` is not installed, `utils.py` falls back to the Python standard library.

## Project layout

```text
week-01/
  day-02.py ... day-05.py   # daily exercise scripts (committed as you learn)
  utils.py                  # shared, importable helpers
PROGRESS.md                 # daily log
```

Day files are standalone exercises. Reuse shared code by importing from `utils.py` instead of copying LLM or helper logic.

## Using `week-01/utils.py`

Run commands from the `week-01/` directory so Python can resolve imports.

### Quick smoke test

```bash
cd week-01
python3 utils.py
```

This runs non-LLM checks plus a short Ollama call. Ollama must be running.

### Import in a day script

```python
from utils import ask_ollama, batch_ask, stats, greet

print(greet("Brandon"))
print(stats([134.0, 1242.0, 73.0]))

answer = ask_ollama(
    "Explain list comprehensions in one sentence.",
    model="qwen2.5-coder:7b",  # use a model you have pulled
)
print(answer)
```

### LLM helpers

| Function | Purpose |
|----------|---------|
| `ask_ollama(prompt, model=..., temperature=0.7)` | Single prompt to local Ollama; returns a stripped string |
| `batch_ask(prompts, model=..., temperature=0.7)` | Run multiple prompts; returns a list of strings |
| `classify_llm_response(text)` | Label response length: `empty`, `short`, `normal`, or `long` |

Example:

```python
from utils import ask_ollama, batch_ask, classify_llm_response

text = ask_ollama("What is 2+2? Answer with one number.", model="qwen2.5-coder:7b")
print(classify_llm_response(text), text)

results = batch_ask(
    ["Name one color.", "Name one animal."],
    model="qwen2.5-coder:7b",
)
print(results)
```

**Defaults:** `ask_ollama` defaults to `qwen3.6:27b`. If that model is not pulled, pass `model=` explicitly (as in the examples above).

**Errors:** If Ollama is not running, you get a clear `ConnectionError` with a hint to run `ollama serve`.

### Exercise helpers (Days 2–5)

| Function | Description |
|----------|-------------|
| `whoami(name, age)` | Greeting string with age + 10 |
| `celsius_to_fahrenheit(temp_c)` | Temperature conversion |
| `area_of_circle(r)` | Circle area using `math.pi` |
| `fizzbuzz(limit=100)` | Print FizzBuzz to stdout |
| `calculate_grade(score)` | Letter grade A–F |
| `is_leap_year(year)` | Leap year check |
| `print_multiplication_table(size=12)` | Formatted table |
| `sum_evens_up_to(limit=1000)` | Sum of even numbers |
| `print_triangle(height)` | Asterisk triangle |
| `find_largest(nums)` | Max without built-in `max()` |
| `stats(numbers)` | `(mean, min, max)` |
| `greet(name, greeting="Hello")` | Greeting with default argument |

Example:

```python
from utils import find_largest, calculate_grade, is_leap_year

print(find_largest([3, 41, 12, 9, 74]))  # 74
print(calculate_grade(87))               # B
print(is_leap_year(2024))                # True
```

## Day files vs utils

- **`day-XX.py`**: Your daily work and commits. Keep implementations here while learning.
- **`utils.py`**: One canonical copy to import from starting Day 6 and beyond.

Both can define the same function during Week 1; the day file proves you wrote it, `utils.py` is what you reuse.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError: No module named 'utils'` | Run from `week-01/` or add that folder to your path |
| `ConnectionError` from `ask_ollama` | Start Ollama: `ollama serve` |
| `model '...' not found` | `ollama list` then `ollama pull <model>` |
| Slow first response | Model loading into VRAM; later calls are faster |
