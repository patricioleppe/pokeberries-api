# Pokeberries Statistics API

Una API desarrollada con **FastAPI** que consume la **PokeAPI** para obtener información sobre berries y generar estadísticas descriptivas agregadas.  
Además, incluye un endpoint para descargar un histograma gráfico de los tiempos de crecimiento (`growth_time`) en formato PNG.

---

## Objetivo

- Entregar estadísticas descriptivas sobre las berries de Pokémon.
- Exponer dos endpoints REST:
  - `/allBerryStats` → Datos estadísticos en formato JSON.
  - `/allBerryStats/plot` → Histograma en formato PNG.
- Incluir:
  - Caché en memoria con TTL.
  - Tests automáticos (Pytest + Respx).
  - Soporte para despliegue en Docker y Fly.io.

---

## Requisitos

- Python 3.12  
- pip  
- Docker y Docker Compose

---

## Instalación local

```bash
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




Ejecución local
# Activar entorno virtual
source venv/bin/activate

# Levantar la API en modo desarrollo
uvicorn app.main:app --reload --port 8000


La API estará disponible en:
http://localhost:8000

Ejecución con Docker
# Levantar contenedores
docker compose up --build

# Ver logs
docker compose logs -f api

Endpoints
GET /allBerryStats

Descripción: Devuelve estadísticas descriptivas sobre las berries.

Ejemplo de uso:

curl -s http://localhost:8000/allBerryStats


Ejemplo de respuesta:

{
  "berries_names": ["aguav", "apicot", "aspear", "babiri", "belue", "bluk", "charti", "cheri"],
  "min_growth_time": 2,
  "median_growth_time": 15.0,
  "max_growth_time": 24,
  "variance_growth_time": 61.495849609375,
  "mean_growth_time": 12.859375,
  "frequency_growth_time": [
    { "growth_time": 2, "frequency": 5 },
    { "growth_time": 3, "frequency": 5 },
    { "growth_time": 4, "frequency": 3 },
    { "growth_time": 5, "frequency": 5 },
    { "growth_time": 6, "frequency": 4 },
    { "growth_time": 8, "frequency": 7 },
    { "growth_time": 12, "frequency": 1 },
    { "growth_time": 15, "frequency": 5 },
    { "growth_time": 18, "frequency": 17 },
    { "growth_time": 24, "frequency": 12 }
  ]
}

GET /allBerryStats/plot

Descripción: Devuelve un histograma en formato PNG con la distribución de growth_time.

Ejemplo de uso:

curl -o plot.png http://localhost:8000/allBerryStats/plot


Resultado esperado:
Imagen PNG con el histograma de frecuencias de crecimiento de las berries.

Variables de entorno

Archivo .env de ejemplo:

POKEAPI_BASE_URL=https://pokeapi.co/api/v2
BERRY_LIMIT=64
CACHE_TTL_SECONDS=600
APP_PORT=8000

Variable	Descripción	Valor por defecto
POKEAPI_BASE_URL	URL base de la PokeAPI	https://pokeapi.co/api/v2
BERRY_LIMIT	Número de berries a consultar	64
CACHE_TTL_SECONDS	Tiempo de vida del caché en segundos	600
APP_PORT	Puerto de la aplicación	8000
Tests

Ejecutar tests en entorno local:

pytest -q


Ejecutar tests dentro de Docker:

docker compose exec api pytest -q


Este proyecto incluye mocks para las llamadas HTTP externas utilizando respx.

Autor

Patricio Leppe
Full Stack Developer — Python | FastAPI | AWS | Odoo | React
GitHub
 · LinkedIn