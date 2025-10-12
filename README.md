Pokeberries Statistics API

Una API en FastAPI que consume la PokeAPI para obtener información de berries y entregar estadísticas agregadas.
También genera un histograma gráfico de los tiempos de crecimiento (growth_time) como imagen PNG.

Objetivo

Construir un servicio que:

Consuma la PokeAPI.

Calcule estadísticas descriptivas de las berries.

Exponga endpoints REST con respuestas en JSON y gráficos PNG.

Use caché en memoria.

Tenga tests automáticos.

Se pueda ejecutar en local, Docker y Fly.io.

Requisitos

Python 3.12

pip

Docker y Docker Compose

Cuenta en Fly.io (opcional para despliegue)

Instalación en Linux
# 1. Clonar el repositorio
git clone git@github.com:patricioleppe/pokeberries-api.git
cd pokeberries-api

# 2. Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Copiar archivo de entorno
cp .env.example .env

Instalación en Windows (PowerShell)
# 1. Clonar el repositorio
git clone git@github.com:patricioleppe/pokeberries-api.git
cd pokeberries-api

# 2. Crear entorno virtual
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Copiar archivo de entorno
copy .env.example .env

Ejecución local

Linux:

source venv/bin/activate
uvicorn app.main:app --reload --port 8000


Windows PowerShell:

.\venv\Scripts\Activate.ps1
uvicorn app.main:app --reload --port 8000


La API estará disponible en:

http://localhost:8000

Documentación interactiva

FastAPI genera automáticamente documentación Swagger y Redoc:

Swagger UI: http://localhost:8000/docs

Redoc: http://localhost:8000/redoc

Ejecución con Docker
docker compose up --build


Ver logs:

docker compose logs -f api

Endpoints
GET /allBerryStats

Devuelve estadísticas descriptivas sobre las berries.

Ejemplo de uso:

curl -s http://localhost:8000/allBerryStats | python -m json.tool


Ejemplo de respuesta:

{"berries_names":["aguav","apicot","aspear","babiri","belue","bluk","charti","cheri","chesto","chilan","chople","coba","colbur","cornn","custap","durin","enigma","figy","ganlon","grepa","haban","hondew","iapapa","jaboca","kasib","kebia","kelpsy","lansat","leppa","liechi","lum","mago","magost","micle","nanab","nomel","occa","oran","pamtre","passho","payapa","pecha","persim","petaya","pinap","pomeg","qualot","rabuta","rawst","razz","rindo","rowap","salac","shuca","sitrus","spelon","starf","tamato","tanga","wacan","watmel","wepear","wiki","yache"],"min_growth_time":2,"median_growth_time":15.0,"max_growth_time":24,"variance_growth_time":61.495849609375,"mean_growth_time":12.859375,"frequency_growth_time":[{"growth_time":2,"frequency":5},{"growth_time":3,"frequency":5},{"growth_time":4,"frequency":3},{"growth_time":5,"frequency":5},{"growth_time":6,"frequency":4},{"growth_time":8,"frequency":7},{"growth_time":12,"frequency":1},{"growth_time":15,"frequency":5},{"growth_time":18,"frequency":17},{"growth_time":24,"frequency":12}]}

GET /allBerryStats/plot

Devuelve un histograma en formato PNG con la distribución de growth_time.

Ejemplo de uso:

curl -o plot.png http://localhost:8000/allBerryStats/plot

Variables de entorno

Ejemplo de .env:

POKEAPI_BASE_URL=https://pokeapi.co/api/v2
BERRY_LIMIT=64
CACHE_TTL_SECONDS=600
APP_PORT=8000

Variable	Descripción	Default
POKEAPI_BASE_URL	URL base de la PokeAPI	https://pokeapi.co/api/v2

BERRY_LIMIT	Número de berries a consultar	64
CACHE_TTL_SECONDS	Tiempo de vida del caché en segundos	600
APP_PORT	Puerto de la aplicación	8000
Tests

Ejecución local:

pytest -q


Ejecución en Docker:

docker compose exec api pytest -q


Incluye mocks para llamadas HTTP externas (respx).

Despliegue en Fly.io
1. Instalar Fly CLI

Linux:

curl -L https://fly.io/install.sh | sh
echo 'export FLYCTL_INSTALL="$HOME/.fly"' >> ~/.zshrc
echo 'export PATH="$FLYCTL_INSTALL/bin:$PATH"' >> ~/.zshrc
exec "$SHELL" -l


Windows (PowerShell):

winget install Fly.io.Flyctl


Verificar instalación:

fly version

2. Autenticarse
fly auth login

3. Crear la app (una sola vez)
fly apps create pokeberries-api


Si el nombre está tomado, usa otro y cámbialo en fly.toml.

4. Desplegar
fly deploy --remote-only -a pokeberries-api

5. Verificar
fly status -a pokeberries-api
fly logs -a pokeberries-api
fly open -a pokeberries-api


Probar el endpoint:

curl -s https://pokeberries-api.fly.dev/allBerryStats | python3 -m json.tool

Autor

Patricio Leppe
Full Stack Developer