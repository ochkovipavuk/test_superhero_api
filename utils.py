import requests

URL = "https://akabab.github.io/superhero-api/api/all.json"


def get_tallest_hero(gender: str, has_work: bool) -> dict | None:
    response = requests.get(URL)
    response.raise_for_status()
    heroes = response.json()

    tallest_hero = None
    max_height = -1

    for hero in heroes:
        hero_gender = hero.get("appearance", {}).get("gender", "-")
        occupation = hero.get("work", {}).get("occupation", "-")

        if hero_gender != gender:
            continue
        if has_work and occupation == "-":
            continue
        if not has_work and occupation != "-":
            continue

        height_str = hero.get("appearance", {}).get("height", ["-", "-"])[1]
        if not height_str.endswith("cm"):
            continue

        try:
            height_cm = int(height_str.replace(" cm", ""))
        except ValueError:
            continue

        if height_cm > max_height:
            max_height = height_cm
            tallest_hero = hero

    return tallest_hero


if __name__ == "__main__":
    import json

    gender = "Male"
    has_work = True
    print(json.dumps(get_tallest_hero(gender, has_work), indent=2))
