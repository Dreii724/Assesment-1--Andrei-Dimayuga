#Exercise 4


score = 0

countries = {
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome",
    "Spain": "Madrid",
    "United Kingdom": "London",
    "Portugal": "Lisbon",
    "Netherlands": "Amsterdam",
    "Belgium": "Brussels",
    "Switzerland": "Bern",
    "Greece": "Athens"
}

for country, capital in countries.items():
    answer = input(f"What is the capital of {country}? ")

    if answer.strip().lower() == capital.lower():
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer is {capital}.")

print(f"\nYour final score: {score} out of {len(countries)}")

