# Write stats(numbers: list[float]) -> tuple[float, float, float]: returns (mean, min, max).
def stats(numbers: list[float]) -> tuple[float, float, float]:
    if len(numbers) == 0:
        raise ValueError("numbers must not be empty")
    return (sum(numbers) / len(numbers), min(numbers), max(numbers))

soln = stats([134.0, 1242.0, 73.0])  # (483.0, 73.0, 1242.0)
print(f'mean = {soln[0]} \nmin = {soln[1]} \nmax = {soln[2]}')

# Write greet(name: str, greeting: str = 'Hello') -> str with default argument.
def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"


print(greet("Brandon"))
print(greet("Brandon", "Hi"))

# Write ask_ollama(prompt: str, model: str = 'qwen3.6:27b', temperature: float = 0.7) -> str. This is your core AI utility function — you'll use it all program.
def ask_ollama(
    prompt: str,
    model: str = "qwen3.6:27b",
    temperature: float = 0.7,
) -> str:
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature},
    }

    try:
        import httpx  # type: ignore

        try:
            with httpx.Client(timeout=120) as client:
                response = client.post(url, json=payload)
                response.raise_for_status()
                text = response.json()["response"]
        except httpx.ConnectError as exc:
            raise ConnectionError(
                "Ollama is not reachable at http://localhost:11434. "
                "Start it with: ollama serve"
            ) from exc
    except ModuleNotFoundError:
        import json
        import urllib.error
        import urllib.request

        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                body = resp.read().decode("utf-8")
        except urllib.error.URLError as exc:
            raise ConnectionError(
                "Ollama is not reachable at http://localhost:11434. "
                "Start it with: ollama serve"
            ) from exc
        text = json.loads(body)["response"]

    return text.strip()


# Test ask_ollama with 3 different prompts. Verify it returns clean strings.
test_prompts = [
    "Reply with exactly one word: blue",
    "What is 2 + 2? Answer with only the number.",
    "Name one programming language. One word only.",
    "What LLM model are you?"
]

# Use a pulled model for smoke tests; default remains qwen3.6:27b (ollama pull qwen3.6:27b).
_smoke_model = "qwen2.5-coder:7b"

for i, prompt in enumerate(test_prompts, start=1):
    answer = ask_ollama(prompt, model=_smoke_model)
    print(f"Prompt {i}: {prompt!r}")
    print(f"Answer {i}: {answer!r}")
    assert isinstance(answer, str) and len(answer) > 0
    assert answer == answer.strip(), "response should be a clean stripped string"
