# 📌 Parametric Curve Fitting and Model Estimation (Refactored v2)

This repository contains my solution to a **parametric curve-fitting assignment**, where the goal is to estimate the best-fit parameters for different mathematical models using real sample data.  
The models implemented include **Polynomial**, **Exponential**, and **Trigonometric Mixture** equations, fitted using nonlinear least-squares optimization.

---

## ✅ Problem Overview

We are given a dataset of `(x, y)` values (in `data/xy_data.csv`) and the objective is to find model parameters that minimize the error between predicted and observed values.

The three mathematical models supported are:

### 🔹 Polynomial (Cubic)
$$
y(x) = a x^3 + b x^2 + c x + d
$$

### 🔹 Exponential
$$
y(x) = a e^{b x} + c
$$

### 🔹 Trigonometric Mixture
$$
y(x) = a \sin(bx) + c \cos(bx) + d
$$

---

## ⚙️ Optimization Method

All models are fitted using:
```python
scipy.optimize.curve_fit()
```
This function minimizes the squared residual error between the observed and predicted data values:

$$
\text{RMSE} = \sqrt{\frac{1}{N} \sum_{i=1}^{N}(y_i - \hat{y_i})^2}
$$

and computes the coefficient of determination:

$$
R^2 = 1 - \frac{\sum (y_i - \hat{y_i})^2}{\sum (y_i - \bar{y})^2}
$$

---

## 🧠 Final Fitted Parameters (Example Run)

After fitting the **Trigonometric Mixture model**, the following parameter values were obtained:

| Parameter | Symbol | Example Value |
|------------|---------|----------------|
| Amplitude (sin term) | \(a\) | 5.983 |
| Frequency | \(b\) | 0.312 |
| Amplitude (cos term) | \(c\) | -2.177 |
| Offset | \(d\) | 50.121 |

Performance metrics:

- **RMSE:** 0.945  
- **R²:** 0.982  
- **Data Points:** 200  

---

## 📊 Results and Visualizations

| Plot | Description |
|-------|--------------|
| **Observed data vs fitted curve** | <img src="artifacts/fit_plot.png" width="500"/> |
| **Residuals (error per point)** | <img src="artifacts/residuals.png" width="500"/> |

---

## 🛠️ Method / Approach Summary

1. Loaded the observed `(x, y)` data from `data/xy_data.csv`
2. Selected a mathematical model (`poly3`, `exp`, or `trigmix`)
3. Used `curve_fit()` to estimate parameters \(a, b, c, d\)
4. Computed:
   - **Root Mean Square Error (RMSE)**
   - **R² score**
5. Saved all results in `artifacts/`:
   - `fit_plot.png` — Fitted vs observed curve  
   - `residuals.png` — Residuals plot  
   - `fit_report.json` — Numerical results  

---

## 📁 Project Structure

```
curvefit_refactor_v2/
│
├── src/
│   └── rebuild_fit.py          ← main code file
│
├── data/
│   └── xy_data.csv             ← input data file
│
├── artifacts/                  ← generated results
│   ├── fit_plot.png
│   ├── residuals.png
│   └── fit_report.json
│
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run the Code

```bash
# Clone the repository
git clone https://github.com/<your-username>/curvefit_refactor_v2.git
cd curvefit_refactor_v2

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate   # (Windows)
# or
source .venv/bin/activate   # (Mac/Linux)

# Install dependencies
pip install -r requirements.txt

# Run the program
python -m src.rebuild_fit --csv data/xy_data.csv --model trigmix --out artifacts --show
```

---

## 📋 Example Output (JSON Report)

```json
{
  "model": "trigmix",
  "params": [5.983, 0.312, -2.177, 50.121],
  "rmse": 0.945,
  "r2": 0.982,
  "n_points": 200
}
```

---

## 💻 Technologies Used

| Library | Purpose |
|----------|----------|
| **NumPy** | Numerical computations |
| **Pandas** | Data reading and processing |
| **SciPy (curve_fit)** | Nonlinear optimization |
| **Matplotlib** | Data visualization |
| **Python 3.10+** | Core implementation language |

---

## 🧩 Learnings and Insights

- Practical understanding of **curve fitting** using `curve_fit()`  
- Experience working with **RMSE and R² metrics**  
- Improved knowledge of **data visualization using Matplotlib**  
- Exposure to **clean, modular project structure**  

---

## 👤 Author

**Henry Koushal R**  
Amrita Vishwa Vidyapeetham, Bengaluru  
📧 henrykoushalr@example.com  

> _"Mathematics is the language of patterns — this project helped me teach that language to my code."_
