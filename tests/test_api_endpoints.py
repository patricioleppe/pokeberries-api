from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_all_berry_stats_content_type():
    resp = client.get("/allBerryStats")
    assert resp.status_code == 200
    assert resp.headers["content-type"].startswith("application/json")
    data = resp.json()
    for key in [
        "berries_names",
        "min_growth_time",
        "median_growth_time",
        "max_growth_time",
        "variance_growth_time",
        "mean_growth_time",
        "frequency_growth_time",
    ]:
        assert key in data
