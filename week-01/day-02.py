from math import pi

# Exercise 1: Hardcode name='Brandon', age=28. Print: 'Hello Brandon! In 10 years you'll be 38.'
name = str('Brandon')
age = int(41)
print(f'Hello {name}! In 10 years you will be 51.')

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
import requests

def ask(prompt: str, model: str = "qwen2.5-coder:7b") -> str:
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt, "stream": False},
    )
    return response.json()["response"]

print(ask("Explain Python f-strings in 3 sentences"))