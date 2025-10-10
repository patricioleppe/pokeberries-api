import json
import pytest
import respx
import httpx
from app.settings import settings
from app.service import fetch_berries, compute_stats

@pytest.mark.asyncio
@respx.mock
async def test_fetch_and_compute_stats_with_mock():
    # 1) /berry/?limit=...
    index_url = f"{settings.POKEAPI_BASE_URL}/berry/?limit={settings.BERRY_LIMIT}"
    respx.get(index_url).mock(
        return_value=httpx.Response(
            200,
            json={"results": [
                {"name": "cheri", "url": f"{settings.POKEAPI_BASE_URL}/berry/1"},
                {"name": "pecha", "url": f"{settings.POKEAPI_BASE_URL}/berry/2"},
                {"name": "rawst", "url": f"{settings.POKEAPI_BASE_URL}/berry/3"},
            ]}
        )
    )
    # 2) detalles de cada berry
    respx.get(f"{settings.POKEAPI_BASE_URL}/berry/1").mock(
        return_value=httpx.Response(200, json={"name": "cheri", "growth_time": 3})
    )
    respx.get(f"{settings.POKEAPI_BASE_URL}/berry/2").mock(
        return_value=httpx.Response(200, json={"name": "pecha", "growth_time": 3})
    )
    respx.get(f"{settings.POKEAPI_BASE_URL}/berry/3").mock(
        return_value=httpx.Response(200, json={"name": "rawst", "growth_time": 6})
    )

    berries = await fetch_berries()
    stats = compute_stats(berries)

    assert stats["min_growth_time"] == 3
    assert stats["max_growth_time"] == 6
    assert stats["mean_growth_time"] == pytest.approx(4.0)
    # frecuencia ordenada por growth_time
    assert stats["frequency_growth_time"][0] == {"growth_time": 3, "frequency": 2}
