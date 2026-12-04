#!/usr/bin/env python3
"""Timestamp-derived feature construction used by the released data protocol."""
from __future__ import annotations

import numpy as np
import pandas as pd


def append_bohai_day_of_year(data: np.ndarray, timestamps) -> np.ndarray:
    """Append sin/cos day-of-year to `[time,node,feature]` observations."""
    dates = pd.to_datetime(timestamps)
    angle = 2.0 * np.pi * dates.dayofyear.to_numpy() / 365.0
    temporal = np.stack((np.sin(angle), np.cos(angle)), axis=-1)
    temporal = np.repeat(temporal[:, None, :], data.shape[1], axis=1)
    return np.concatenate((data, temporal), axis=-1)


def append_pems_calendar(data: np.ndarray, timestamps) -> np.ndarray:
    """Append normalized time-of-day and day-of-week to traffic observations."""
    dates = pd.to_datetime(timestamps)
    seconds = dates.hour * 3600 + dates.minute * 60 + dates.second
    time_of_day = np.asarray(seconds, dtype=np.float64) / 86400.0
    day_of_week = dates.dayofweek.to_numpy(dtype=np.float64)
    temporal = np.stack((time_of_day, day_of_week), axis=-1)
    temporal = np.repeat(temporal[:, None, :], data.shape[1], axis=1)
    return np.concatenate((data, temporal), axis=-1)

