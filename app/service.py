import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import asyncio
from collections import Counter
from statistics import mean, median, pvariance
from typing import List, Dict
import httpx
from cachetools import TTLCache
from .settings import settings

# Cache simple por clave -> dict con stats
_cache = TTLCache(maxsize=16, ttl=settings.CACHE_TTL_SECONDS)

async def fetch_berries() -> List[Dict]:
    async with httpx.AsyncClient(timeout=30.0) as client:
        # CONSTRUIR EXACTAMENTE LO QUE MOCKEA EL TEST:
        #   f"{settings.POKEAPI_BASE_URL}/berry/?limit={settings.BERRY_LIMIT}"
        url = f"{settings.POKEAPI_BASE_URL}/berry/?limit={settings.BERRY_LIMIT}"
        resp = await client.get(url)
        resp.raise_for_status()
        data = resp.json()
        berries = data.get("results", [])

        async def fetch_one(item):
            r = await client.get(item["url"])
            r.raise_for_status()
            return r.json()

        details = await asyncio.gather(*[fetch_one(b) for b in berries])
        return details


def compute_stats(berries: List[Dict]) -> Dict:
    names = [b["name"] for b in berries]
    times = [int(b.get("growth_time", 0)) for b in berries if b.get("growth_time") is not None]

    if not times:
        return {
            "berries_names": names,
            "min_growth_time": 0,
            "median_growth_time": 0.0,
            "max_growth_time": 0,
            "variance_growth_time": 0.0,
            "mean_growth_time": 0.0,
            "frequency_growth_time": []
        }

    freq_list = [{"growth_time": k, "frequency": v} for k, v in sorted(Counter(times).items())]

    return {
        "berries_names": sorted(names),
        "min_growth_time": min(times),
        "median_growth_time": float(median(times)),
        "max_growth_time": max(times),
        "variance_growth_time": float(pvariance(times)),
        "mean_growth_time": float(mean(times)),
        "frequency_growth_time": freq_list
    }

async def get_stats_cached() -> Dict:
    key = "allBerryStats"
    if key in _cache:
        return _cache[key]
    berries = await fetch_berries()
    stats = compute_stats(berries)
    _cache[key] = stats
    return stats

async def get_stats_plot_cached() -> bytes:
    """
    Devuelve un PNG (bytes) con histograma de growth_time.
    Cachea la imagen para no recalcular siempre.
    """
    key = "allBerryStats:plot_png_v1"
    if key in _cache:
        return _cache[key]

    stats = await get_stats_cached()
    # reconstruimos la lista de tiempos a partir de la frecuencia
    times = []
    for item in stats["frequency_growth_time"]:
        times.extend([item["growth_time"]] * int(item["frequency"]))

    # gráfico
    fig, ax = plt.subplots(figsize=(6, 4), dpi=120)
    ax.hist(times, bins=10)
    ax.set_title("Berry growth_time - histogram")
    ax.set_xlabel("growth_time (hours)")
    ax.set_ylabel("count")
    ax.grid(True, alpha=0.3)

    buf = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png")
    plt.close(fig)
    buf.seek(0)
    png_bytes = buf.getvalue()

    _cache[key] = png_bytes
    return png_bytes
