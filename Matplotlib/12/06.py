import pandas as pd
import numpy as np

rng = np.random.default_rng(16)
n = 40

data = pd.DataFrame({
    "测量编号": np.arange(1, n + 1),
    "采集时间": pd.date_range(
        "2026-09-01 08:00",
        periods=n,
        freq="h"
    ),
    "实验组": np.where(
        np.arange(n) % 2 == 0, "A组", "B组"
    ),
    "质心X": np.round(
        320 + rng.normal(0, 0.33, n), 3
    ),
    "质心Y": np.round(
        240 + rng.normal(0, 0.29, n), 3
    ),
    "峰值强度": rng.integers(145, 235, n)
})

data["误差像素"] = np.round(
    np.hypot(
        data["质心X"] - 320,
        data["质心Y"] - 240
    ), 3
)

data.to_csv(
    "laser_measurements_matplotlib16.csv",
    index=False,
    encoding="utf-8-sig"
)
