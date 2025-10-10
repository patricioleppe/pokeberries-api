from pydantic import BaseModel
from typing import List, Dict

class FrequencyItem(BaseModel):
    growth_time: int
    frequency: int

class BerryStats(BaseModel):
    berries_names: List[str]
    min_growth_time: int
    median_growth_time: float
    max_growth_time: int
    variance_growth_time: float
    mean_growth_time: float
    frequency_growth_time: List[FrequencyItem]
