import pytest
from app.service import compute_stats

def test_compute_stats_basic():
    berries = [
        {"name": "cheri", "growth_time": 3},
        {"name": "pecha", "growth_time": 3},
        {"name": "rawst", "growth_time": 6},
    ]
    stats = compute_stats(berries)
    assert stats["min_growth_time"] == 3
    assert stats["max_growth_time"] == 6
    assert stats["mean_growth_time"] == pytest.approx(4.0)
    assert any(i["growth_time"] == 3 and i["frequency"] == 2 for i in stats["frequency_growth_time"])
