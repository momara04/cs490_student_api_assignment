import requests

# API endpoint
url = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"

data = {
    "UCID": "mro6",
    "first_name": "Matthew",
    "last_name": "O'Mara",
    "github_username": "momara04",
    "discord_username": "itsmatty0",
    "favorite_cartoon": "Regular Show",
    "favorite_language": "JavaScript",
    "movie_or_game_or_book": "Super Mario Maker",
    "section": "103"
}

try:
    response = requests.post(url, json=data)
    response.raise_for_status()

    print("Status:", response.status_code)
    print("Response:", response.text)

except requests.exceptions.RequestException as e:
    print("Error while sending request:", e)
