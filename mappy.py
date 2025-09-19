import requests
import json

API_KEY = "AlzaSyDk34xAZPjvGfa9sBsfqPqvWjy1kQc9PMC"

def get_places(query, output_file="results.txt"):
    url = f"https://maps.googleapis.com/maps/api/place/textsearch/json?query={query}&key={API_KEY}"
    response = requests.get(url)
    data = response.json()

    results = []
    for place in data.get("results", []):
        place_id = place.get("place_id")
        details = get_place_details(place_id)
        results.append(details)

    # Save to file
    with open(output_file, "w", encoding="utf-8") as f:
        for item in results:
            f.write(json.dumps(item, ensure_ascii=False, indent=2))
            f.write("\n\n")

    print(f" Found {len(results)} results. Saved to {output_file}")


def get_place_details(place_id):
    url = f"https://maps.googleapis.com/maps/api/place/details/json?place_id={place_id}&fields=name,formatted_address,rating,formatted_phone_number,website&key={API_KEY}"
    response = requests.get(url)
    details = response.json().get("result", {})

    return {
        "name": details.get("name"),
        "address": details.get("formatted_address"),
        "rating": details.get("rating"),
        "phone": details.get("formatted_phone_number"),
        "website": details.get("website"),
    }


if _name_ == "_main_":
    get_places("software companies in Hyderabad")