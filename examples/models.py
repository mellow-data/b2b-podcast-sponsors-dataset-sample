"""Typed Python dataclass and CSV/Parquet loader for B2B Podcast Spoken Sponsors & Promo Codes Sample Dataset."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, List, Optional


@dataclass
class ApifyAudioIntelRecord:
    podcast_title: Optional[Any] = None
    feed_category: Optional[Any] = None
    episode_title: Optional[Any] = None
    published_at: Optional[Any] = None
    duration_sec: Optional[Any] = None
    extraction_source: Optional[Any] = None
    sponsor_brand: Optional[Any] = None
    sponsor_domain: Optional[Any] = None
    promo_code: Optional[Any] = None
    ad_placement: Optional[Any] = None
    timestamp_sec: Optional[Any] = None
    confidence: Optional[Any] = None


def load_sample_csv(path: Path = Path('data/sample.csv')) -> List[ApifyAudioIntelRecord]:
    with path.open('r', encoding='utf-8', newline='') as f:
        return [ApifyAudioIntelRecord(**row) for row in csv.DictReader(f)]
