from fastapi import FastAPI, Response
from fastapi.responses import JSONResponse, StreamingResponse
from .schemas import BerryStats
from .service import get_stats_cached
from .settings import settings

app = FastAPI(title="Pokeberries Statistics API")

@app.get("/allBerryStats", response_model=BerryStats)
async def all_berry_stats():
    stats = await get_stats_cached()
    # Forzar content-type application/json (FastAPI ya lo hace, pero cumplimos explícito)
    return JSONResponse(content=stats, media_type="application/json")

# Extra mile: gráfico (histograma) como PNG
@app.get("/allBerryStats/plot")
async def plot_histogram():
    stats = await get_stats_cached()
    import io
    import matplotlib.pyplot as plt

    times = []
    for item in stats["frequency_growth_time"]:
        times.extend([item["growth_time"]] * item["frequency"])

    buf = io.BytesIO()
    plt.figure()
    plt.hist(times, bins="auto")
    plt.title("Berry growth_time histogram")
    plt.xlabel("growth_time")
    plt.ylabel("frequency")
    plt.tight_layout()
    plt.savefig(buf, format="png")
    plt.close()
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")
