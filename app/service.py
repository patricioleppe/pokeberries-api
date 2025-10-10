# import os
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
