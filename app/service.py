# import os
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
    import io
    from matplotlib.ticker import MaxNLocator
    from textwrap import fill

    key = "allBerryStats:plot_png_v3"
    if key in _cache:
        return _cache[key]

    stats = await get_stats_cached()

    # Agrupar nombres por growth_time
    grouped = {}
    for item in stats["frequency_growth_time"]:
        grouped[item["growth_time"]] = []

    for name, gtime in zip(stats["berries_names"], [
        int(b.get("growth_time", 0)) for b in await fetch_berries()
    ]):
        if gtime in grouped:
            grouped[gtime].append(name)

    times = sorted(grouped.keys())
    freqs = [len(grouped[t]) for t in times]

    fig, ax = plt.subplots(figsize=(10, 5), dpi=120)
    bars = ax.bar(times, freqs, width=0.8, align="center", edgecolor="black")

    ax.set_title(
        f"Berry growth_time (N={sum(freqs)}) — mean={stats['mean_growth_time']:.1f}h, median={stats['median_growth_time']:.1f}h"
    )
    ax.set_xlabel("growth_time (hours)")
    ax.set_ylabel("frequency")
    ax.set_xticks(times)
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))

    # Líneas de referencia
    ax.axvline(stats["mean_growth_time"], linestyle="--", linewidth=1, label="mean")
    ax.axvline(stats["median_growth_time"], linestyle=":", linewidth=1, label="median")
    ax.legend(loc="upper right", frameon=False)

    # Grid suave
    ax.grid(axis="y", alpha=0.3)

    # Etiquetas con nombres arriba de cada barra
    for t, bar in zip(times, bars):
        berry_names = grouped[t]
        # Agrupar nombres en varias líneas si hay muchos
        label = fill(", ".join(berry_names), width=25)
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            label,
            ha='center',
            va='bottom',
            fontsize=7,
            rotation=90
        )

    fig.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    plt.close(fig)
    buf.seek(0)
    png_bytes = buf.getvalue()
    _cache[key] = png_bytes
    return png_bytes
