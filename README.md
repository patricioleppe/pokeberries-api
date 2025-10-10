Descripción del objetivo.

Requisitos (Python 3.12, pip, Docker)

Instalación (crear venv, pip install, copiar .env)

Ejecución local (uvicorn)

Docker (docker compose up)

Endpoints:

/allBerryStats (formato + ejemplo real).

/allBerryStats/plot (PNG).


Config por variables de entorno.
Tests (pytest -q), nota de mocks.


pokeberries-api 
 
curl -s http://localhost:8000/allBerryStats | python -m json.tool 

{ "berries_names": [ "aguav", "apicot", "aspear", "babiri", "belue", "bluk", "charti", "cheri", "chesto", "chilan", "chople", "coba", "colbur", "cornn", "custap", "durin", "enigma", "figy", "ganlon", "grepa", "haban", "hondew", "iapapa", "jaboca", "kasib", "kebia", "kelpsy", "lansat", "leppa", "liechi", "lum", "mago", "magost", "micle", "nanab", "nomel", "occa", "oran", "pamtre", "passho", "payapa", "pecha", "persim", "petaya", "pinap", "pomeg", "qualot", "rabuta", "rawst", "razz", "rindo", "rowap", "salac", "shuca", "sitrus", "spelon", "starf", "tamato", "tanga", "wacan", "watmel", "wepear", "wiki", "yache" ], "min_growth_time": 2, "median_growth_time": 15.0, "max_growth_time": 24, "variance_growth_time": 61.495849609375, "mean_growth_time": 12.859375, "frequency_growth_time": [ { "growth_time": 2, "frequency": 5 }, { "growth_time": 3, "frequency": 5 }, { "growth_time": 4, "frequency": 3 }, { "growth_time": 5, "frequency": 5 }, { "growth_time": 6, "frequency": 4 }, { "growth_time": 8, "frequency": 7 }, { "growth_time": 12, "frequency": 1 }, { "growth_time": 15, "frequency": 5 }, { "growth_time": 18, "frequency": 17 }, { "growth_time": 24, "frequency": 12 } ] }

