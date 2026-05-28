# Multiplication Table -> Print a formatted 12x12 multiplication table using nested loops.
for number in range(1, 13):
    for product in range(number, number * 13, number):
        print(f"{product:>4d}", end="")
    print()

# Sum all even numbers 1-1000 using a loop. Answer: 250500.
val = 0
for num in range(2, 1001, 2):  # or: if num % 2 == 0
    val += num
print(f' Sum of all even numbers from 1 to 1000 is {val}')

# print_triangle(height): left-aligned asterisk triangle.
def print_triangle(height: int) -> None:
    for val in range(1, height + 1):
        print("*" * val)

print_triangle(12)

# find_largest(nums): largest without max(). Test: [3,41,12,9,74] → 74.
def find_largest(nums: list[int]) -> int:
    if len(nums) == 0:
        raise ValueError("nums must not be empty")

    largest = nums[0]
    for n in nums[1:]:
        if n > largest:
            largest = n
    return largest


print(find_largest([3, 41, 12, 9, 74]))

# AI PATTERN: Write batch_ask(prompts: list[str]) that loops through a list of prompts and collects responses. Use httpx (not async yet). This is how you'll run prompt evaluations.
def batch_ask(prompts: list[str], model: str = "qwen2.5-coder:7b") -> list[str]:
    url = "http://localhost:11434/api/generate"
    responses: list[str] = []

    # Prefer httpx if installed (as requested), otherwise fall back to stdlib.
    try:
        import httpx  # type: ignore

        with httpx.Client(timeout=30) as client:
            for prompt in prompts:
                r = client.post(url, json={"model": model, "prompt": prompt, "stream": False})
                r.raise_for_status()
                responses.append(r.json()["response"])
        return responses
    except ModuleNotFoundError:
        import json
        import urllib.request

        for prompt in prompts:
            payload = {"model": model, "prompt": prompt, "stream": False}
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                url,
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                body = resp.read().decode("utf-8")
            responses.append(json.loads(body)["response"])
        return responses


prompts = [
    "How many toes does a person have?",
    "When did humans first land on the moon?",
    "Who is considered the worst president in recent history?",
]
print(batch_ask(prompts))
