import requests


class ArtInstituteService:
    BASE_URL = "https://api.artic.edu/api/v1/artworks"

    @classmethod
    def get_artwork(cls, artwork_id):

        response = requests.get(
            f"{cls.BASE_URL}/{artwork_id}",
            timeout=5
        )

        if response.status_code != 200:
            return None

        data = response.json()["data"]

        return {
            "id": data["id"],
            "title": data["title"]
        }
