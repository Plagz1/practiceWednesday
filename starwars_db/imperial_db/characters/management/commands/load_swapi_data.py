import requests
from django.core.management.base import BaseCommand
from characters.models import Character, Starship

requests.packages.urllib3.disable_warnings()

def get_all_characters():
    url = "https://swapi.dev/api/people/"
    results = []
    while url:
        resp = requests.get(url, verify=False)
        data = resp.json()
        results.extend(data['results'])
        url = data['next']
    return results

def get_starship_by_url(starship_url):
    resp = requests.get(starship_url, verify=False)
    if resp.status_code == 200:
        return resp.json()
    return None

class Command(BaseCommand):
    help = 'Загружает персонажей и их корабли из SWAPI'

    def handle(self, *args, **kwargs):
        Character.objects.all().delete()
        Starship.objects.all().delete()

        characters = get_all_characters()
        self.stdout.write(f'Найдено {len(characters)} персонажей')

        starship_cache = {}

        for char in characters:
            # Получаем корабли (список URL)
            starship_urls = char.get('starships', [])
            starship_obj = None

            if starship_urls:
                starship_url = starship_urls[0]
                if starship_url in starship_cache:
                    starship_obj = starship_cache[starship_url]
                else:
                    ship_data = get_starship_by_url(starship_url)
                    if ship_data:  # ← вот здесь должно быть условие!
                        ship, created = Starship.objects.get_or_create(
                            name=ship_data['name'],
                            defaults={
                                'model': ship_data['model'],
                                'manufacturer': ship_data['manufacturer'],
                                'length': ship_data.get('length', 'unknown'),
                                'cargo_capacity': ship_data.get('cargo_capacity', 'unknown'),
                                'starship_class': ship_data.get('starship_class', 'unknown'),
                            }
                        )
                        starship_cache[starship_url] = ship
                        starship_obj = ship

            # Создаём персонажа
            Character.objects.create(
                name=char['name'],
                birth_year=char.get('birth_year', 'unknown'),
                gender=char.get('gender', 'unknown'),
                height=char.get('height', 'unknown'),
                mass=char.get('mass', 'unknown'),
                homeworld=char.get('homeworld', 'unknown'),
                starship=starship_obj
            )

        self.stdout.write(
            self.style.SUCCESS('Данные успешно загружены!')
        )