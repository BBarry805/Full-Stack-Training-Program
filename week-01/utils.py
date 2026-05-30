"""Shared utilities for week-01 exercises."""

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "qwen3.6:27b"
DEFAULT_TIMEOUT = 120


def ask_ollama(
    prompt: str,
    model: str = DEFAULT_MODEL,
    temperature: float = 0.7,
) -> str:
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature},
    }

    try:
        import httpx  # type: ignore

        try:
            with httpx.Client(timeout=DEFAULT_TIMEOUT) as client:
                response = client.post(OLLAMA_URL, json=payload)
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
            OLLAMA_URL,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=DEFAULT_TIMEOUT) as resp:
                body = resp.read().decode("utf-8")
        except urllib.error.URLError as exc:
            raise ConnectionError(
                "Ollama is not reachable at http://localhost:11434. "
                "Start it with: ollama serve"
            ) from exc
        text = json.loads(body)["response"]

    return text.strip()


def batch_ask(
    prompts: list[str],
    model: str = "qwen2.5-coder:7b",
    temperature: float = 0.7,
) -> list[str]:
    return [
        ask_ollama(prompt, model=model, temperature=temperature)
        for prompt in prompts
    ]


def classify_llm_response(text: str) -> str:
    length = len(text)
    if length < 5:
        return "empty"
    if length < 100:
        return "short"
    if length < 1000:
        return "normal"
    return "long"


# --- Day 2 ---


def whoami(name: str, age: int) -> str:
    return f"Hello {name}! In 10 years you will be {age + 10}."


def celsius_to_fahrenheit(temp_c: float) -> float:
    return (temp_c * 9 / 5) + 32


def area_of_circle(r: float) -> float:
    from math import pi

    return pi * r**2


# --- Day 3 ---


def fizzbuzz(limit: int = 100) -> None:
    for num in range(1, limit + 1):
        if num % 15 == 0:
            print(f"{num} FizzBuzz")
        elif num % 3 == 0:
            print(f"{num} Fizz")
        elif num % 5 == 0:
            print(f"{num} Buzz")
        else:
            print(num)


def calculate_grade(score: int) -> str:
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def is_leap_year(year: int) -> bool:
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


# --- Day 4 ---


def print_multiplication_table(size: int = 12) -> None:
    for number in range(1, size + 1):
        for product in range(number, number * (size + 1), number):
            print(f"{product:>4d}", end="")
        print()


def sum_evens_up_to(limit: int = 1000) -> int:
    return sum(num for num in range(2, limit + 1, 2))


def print_triangle(height: int) -> None:
    for row in range(1, height + 1):
        print("*" * row)


def find_largest(nums: list[int]) -> int:
    if len(nums) == 0:
        raise ValueError("nums must not be empty")

    largest = nums[0]
    for n in nums[1:]:
        if n > largest:
            largest = n
    return largest


# --- Day 5 ---


def stats(numbers: list[float]) -> tuple[float, float, float]:
    if len(numbers) == 0:
        raise ValueError("numbers must not be empty")
    return (sum(numbers) / len(numbers), min(numbers), max(numbers))


def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"


if __name__ == "__main__":
    print(whoami("Brandon", 41))
    print(f"0 C -> {celsius_to_fahrenheit(0)} F")
    print(f"Circle r=12 area: {area_of_circle(12):.2f}")
    print(calculate_grade(95), calculate_grade(79), calculate_grade(20))
    print(is_leap_year(2024), is_leap_year(1986))
    print(find_largest([3, 41, 12, 9, 74]))
    print(stats([134.0, 1242.0, 73.0]))
    print(greet("Brandon"))

    smoke_model = "qwen2.5-coder:7b"
    answer = ask_ollama("Reply with exactly one word: green", model=smoke_model)
    print(f"classify: {classify_llm_response(answer)!r} -> {answer!r}")

    batch = batch_ask(
        ["What is 2+2? One number only.", "Name one color. One word only."],
        model=smoke_model,
    )
    print(batch)
