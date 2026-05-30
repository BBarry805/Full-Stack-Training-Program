from ast import Num
from math import pi
import requests

# DAY 2: FUNCTIONS

# Exercise 1: Hardcode name='Brandon', age=28. Print: 'Hello Brandon! In 10 years you'll be 38.'
def whoami(name, age):
    print(f'Hello {name}! In 10 years I will be 51.')
whoami("Brandon", 41)

# Exercise 2: Celsius to Fahrenheit converter. Test: 0→32, 100→212, 37→98.6.
def celcius2farenheit(temp_c):
    temp_f = ((temp_c * 9/5) + 32)
    print(f'{temp_c} degrees C is {temp_f} degrees F')

celcius2farenheit(0)
celcius2farenheit(100)
celcius2farenheit(37)

# Exercise 3: Area of a circle given radius=5 using math.pi. Print to 2 decimal places.
def AreaOfCircle(r):
    area = pi * r ** 2
    return area

r = 12
ans = AreaOfCircle(12)

print(f'The area of a circle with radius {r} is {ans:.2f}')

# BONUS: Call your local LLM to explain f-strings (works with or without `requests`).
def ask(prompt: str, model: str = "qwen2.5-coder:7b") -> str:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt, "stream": False},
    )
    return response.json()["response"]

print(ask("Explain Python f-strings in 3 sentences"))

# Exercise 3: Area of a circle given radius=5 using math.pi. Print to 2 decimal places.
def AreaOfCircle(r):
    area = pi * r ** 2
    return area

r = 12
ans = AreaOfCircle(12)

print(f'The area of a circle with radius {r} is {ans:.2f}')

# BONUS: Call your local LLM to explain f-strings (works with or without `requests`).

def ask(prompt: str, model: str = "qwen2.5-coder:7b") -> str:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt, "stream": False},
    )
    return response.json()["response"]

print(ask("Explain Python f-strings in 3 sentences"))


###~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~


# DAY 3: CONDITIONALS
# FizzBuzz Game - FizzBuzz 1-100: multiples of 3→Fizz, 5→Buzz, both→FizzBuzz.
def FizzBuzz(num):
    for num in range(1,num+1):
        if num % 3 == 0:
            print(num, 'Fizz')
        if num % 5 == 0:
            print(num, 'Buzz')
        if num % 3 == 0 and num % 5 == 0:
            print(num, 'FizzBuzz')

FizzBuzz(67)


# Grade Calcualtor - calculate_grade(score): 90-100→A, 80-89→B, 70-79→C, 60-69→D, <60→F. Test all boundaries.
def GradeCalculator(num):
    if num >= 90:
        return str('A')
    if num >= 80 and num < 90:
        return str('B')
    if num >= 70 and num < 80:
        return str('C')
    if num >= 60 and num < 70:
        return str('D')
    if num < 60:
        return str('F')

print(GradeCalculator(95))
print(GradeCalculator(80))
print(GradeCalculator(79))
print(GradeCalculator(67))
print(GradeCalculator(20))


# Leap Year Checker - classify_llm_response(text): return 'empty' if len<5, 'short' if len<100, 'normal' if len<1000, 'long' otherwise. You'll use this pattern constantly.
def LeapYear(year):
    if (year % 4 == 0) and (year % 100 != 0) or (year % 400 == 0):
        return print(f'{year} is a leap year')
    else:
        return print(f'{year} is not a leap year')

print(LeapYear(1947))
print(LeapYear(2024))
print(LeapYear(1986))

# classify_llm_response(text): return 'empty' if len<5, 'short' if len<100, 'normal' if len<1000, 'long' otherwise. You'll use this pattern constantly.

def ask(prompt: str, model: str = "qwen2.5-coder:7b") -> str:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt, "stream": False},
    )

    answer = response.json()["response"]

    if len(answer) < 5:
        return str("empty: " + answer)

    elif len(answer) < 100:
        return str("short: " + answer)

    elif len(answer) < 1000:
        return str("normal: " + answer)

    else:
        return str("long: " + answer)

print(ask("When was the United States Marine Corps founded?"))


###~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~


# DAY 4: FUNCTIONS
# Multiplication Table -> Print a formatted 12x12 multiplication table using nested loops.
def MultiplicationTable(size):
    for number in range(1, size+1):
        for product in range(number, number * 13, number):
            print(f"{product:>4d}", end="")
        print()
MultiplicationTable(10)


# Sum all even numbers 1-1000 using a loop. Answer: 250500.
def NumSum(num):
    val = 0
    for num in range(2, num+1, 2):  # or: if num % 2 == 0
        val += num
    print(f' Sum of all even numbers from 1 to 1000 is {val}')
NumSum(1000)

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

