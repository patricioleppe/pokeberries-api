import io
from fastapi import FastAPI
from fastapi.responses import JSONResponse, StreamingResponse
from .schemas import BerryStats
from .service import get_stats_cached, get_stats_plot_cached

app = FastAPI(title="Pokeberries Statistics API")

@app.get("/")
def index():
    return JSONResponse(content={"message": "Pokeberries Statistics API"}, media_type="application/json")

@app.get("/allBerryStats", response_model=BerryStats)
async def all_berry_stats():
    stats = await get_stats_cached()
    return JSONResponse(content=stats, media_type="application/json")


@app.get("/allBerryStats/plot")
async def plot_histogram():
    png_bytes = await get_stats_plot_cached()
    return StreamingResponse(io.BytesIO(png_bytes), media_type="image/png")

