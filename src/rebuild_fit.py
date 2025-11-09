"""
Refactored curve-fitting CLI.
Clean version — fully working.
"""

from __future__ import annotations
import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Tuple

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# --------------------------- Models ---------------------------------

def model_poly3(x: np.ndarray, a: float, b: float, c: float, d: float) -> np.ndarray:
    return a * x**3 + b * x**2 + c * x + d

def model_exp(x: np.ndarray, a: float, b: float, c: float) -> np.ndarray:
    return a * np.exp(b * x) + c

def model_trigmix(x: np.ndarray, a: float, b: float, c: float, d: float) -> np.ndarray:
    return a * np.sin(b * x) + c * np.cos(b * x) + d

MODEL_REGISTRY: dict[str, Callable[..., np.ndarray]] = {
    "poly3": model_poly3,
    "exp": model_exp,
    "trigmix": model_trigmix,
}

# --------------------------- Data -----------------------------------

def read_xy(csv_path: Path) -> Tuple[np.ndarray, np.ndarray]:
    df = pd.read_csv(csv_path)
    if not {"x", "y"}.issubset(df.columns):
        raise ValueError("CSV must contain columns: x, y")
    return df["x"].to_numpy(), df["y"].to_numpy()

# --------------------------- Fitting --------------------------------

@dataclass
class FitResult:
    params: list[float]
    rmse: float
    r2: float
    covariance_diag: list[float]

def fit_model(x: np.ndarray, y: np.ndarray, model_name: str) -> FitResult:
    model = MODEL_REGISTRY[model_name]

    if model_name == "poly3":
        p0 = [0, 0, 0, np.median(y)]
    elif model_name == "exp":
        p0 = [y.max() - y.min(), 0.01, y.min()]
    else:
        p0 = [np.std(y), 0.1, np.std(y), np.mean(y)]

    popt, pcov = curve_fit(model, x, y, p0=p0, maxfev=20000)
    y_hat = model(x, *popt)

    residuals = y - y_hat
    rmse = float(np.sqrt(np.mean(residuals**2)))
    ss_res = float(np.sum(residuals**2))
    ss_tot = float(np.sum((y - np.mean(y))**2))
    r2 = float(1.0 - ss_res / ss_tot) if ss_tot != 0 else float("nan")

    return FitResult(list(map(float, popt)), rmse, r2, np.diag(pcov).tolist())

# --------------------------- Plotting -------------------------------

def plot_fit(x: np.ndarray, y: np.ndarray, y_hat: np.ndarray, out_dir: Path, show: bool) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    # Fit overlay
    plt.figure()
    plt.scatter(x, y, s=10, label="observations")
    order = np.argsort(x)
    plt.plot(x[order], y_hat[order], linewidth=2, label="fit")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Curve Fit (refactor v2)")
    plt.legend()
    plt.savefig(out_dir / "fit_plot.png", format="png")
    plt.close()

    # Residuals
    residuals = y - y_hat
    plt.figure()
    plt.scatter(x, residuals, s=10)
    plt.axhline(0, linestyle="--")
    plt.xlabel("x")
    plt.ylabel("residual")
    plt.title("Residuals")
    plt.savefig(out_dir / "residuals.png", format="png")
    plt.close()

    if show:
        plt.figure()
        plt.scatter(x, y, s=10, label="obs")
        order = np.argsort(x)
        plt.plot(x[order], y_hat[order], linewidth=2, label="fit")
        plt.legend()
        plt.show()

# --------------------------- CLI ------------------------------------

def main():
    ap = argparse.ArgumentParser(description="Minimal, clean curve-fitting CLI (refactor v2).")
    ap.add_argument("--csv", type=Path, default=Path("data/xy_data.csv"))
    ap.add_argument("--model", type=str, default="trigmix", choices=list(MODEL_REGISTRY.keys()))
    ap.add_argument("--out", type=Path, default=Path("artifacts"))
    ap.add_argument("--show", action="store_true")
    args = ap.parse_args()

    x, y = read_xy(args.csv)
    fit = fit_model(x, y, args.model)
    model = MODEL_REGISTRY[args.model]
    y_hat = model(x, *fit.params)

    args.out.mkdir(parents=True, exist_ok=True)
    report = {
        "model": args.model,
        "params": fit.params,
        "rmse": fit.rmse,
        "r2": fit.r2,
        "n_points": int(len(x)),
        "csv": str(args.csv)
    }
    (args.out / "fit_report.json").write_text(json.dumps(report, indent=2))
    plot_fit(x, y, y_hat, args.out, args.show)

if __name__ == "__main__":
    main()
