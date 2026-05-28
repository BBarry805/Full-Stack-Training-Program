# FizzBuzz Game - FizzBuzz 1-100: multiples of 3→Fizz, 5→Buzz, both→FizzBuzz.
for num in range(1,101):
    if num % 3 == 0:
        print(num, 'Fizz')
    if num % 5 == 0:
        print(num, 'Buzz')
    if num % 3 == 0 and num % 5 == 0:
        print(num, 'FizzBuzz')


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
import requests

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