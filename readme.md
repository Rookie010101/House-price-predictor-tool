# 🏠 House Price Prediction — Linear Regression in Python

> **A from-scratch implementation of Simple Linear Regression in Python — manually computing slope and intercept using NumPy & Pandas, wrapped in an interactive CLI prediction tool.**

---

## 🗂️ Project Overview

This project implements **Simple Linear Regression from the ground up** using core Python libraries. Rather than using `sklearn` or any ML framework, the model manually calculates the **slope (m)** and **intercept (c)** using the Ordinary Least Squares (OLS) formula — then wraps it in a clean, interactive **command-line tool** that lets users predict house prices in real time.

It bridges the gap between mathematical understanding and practical Python programming.

---

## 🧰 Concepts & Techniques Demonstrated

| # | Concept | Implementation |
|---|---------|---------------|
| 1 | **Linear Regression (OLS)** | Manual formula — no sklearn |
| 2 | **Data Handling** | `pandas` DataFrame |
| 3 | **Vectorised Math** | `numpy` operations |
| 4 | **Mean Calculation** | `df["col"].mean()` |
| 5 | **Deviation & Products** | Vectorised column arithmetic |
| 6 | **Slope Calculation** | `Σ(X-X̄)(Y-Ȳ) / Σ(X-X̄)²` |
| 7 | **Intercept Calculation** | `c = Ȳ - m × X̄` |
| 8 | **Prediction Function** | Custom `price_predictor(size)` |
| 9 | **Interactive CLI** | `while` loop + `match-case` |

---

## 📐 The Math Behind It

### Model Equation
```
Y = mX + c

Where:
  Y  = Predicted House Price (₹)
  X  = House Size (Sq. Ft)
  m  = Slope
  c  = Intercept
```

### Slope Formula
```
m = Σ[(Xi - X̄)(Yi - Ȳ)] / Σ[(Xi - X̄)²]
```

### Intercept Formula
```
c = Ȳ - m × X̄
```


---

## 📊 Training Dataset

The model is trained on **4 data points** representing house sizes and their market prices:

| House Size (Sq. Ft) | Price (₹) |
|--------------------|----------|
| 1000               | 20,00,000 |
| 1500               | 20,50,000 |
| 2000               | 21,00,000 |
| 2500               | 21,50,000 |

```python
data = {
    "size":  [1000, 1500, 2000, 2500],
    "price": [2000000, 2050000, 2100000, 2150000]
}
df = pd.DataFrame(data)
```

---

## 🔬 Computed Model Parameters

After running the OLS calculation on the training data:

| Parameter | Value |
|-----------|-------|
| Mean House Size (X̄) | 1,750 Sq. Ft |
| Mean Price (Ȳ) | ₹20,75,000 |
| **Slope (m)** | **100.0** |
| **Intercept (c)** | **19,00,000.0** |

**Final Model:**
```
Predicted Price (₹) = 100 × House Size + 19,00,000
```

---

## 🖥️ Interactive CLI Tool

The script includes a menu-driven loop using Python's `match-case` (introduced in Python 3.10), allowing users to repeatedly query house prices without restarting the program.



**Sample Prediction:**
> A house of **5,000 sq. ft.** → Predicted Price = `100 × 5000 + 1,900,000` = **₹24,00,000** ✅

![CLI Tool Output](house_price_predictor.png)

---

## 📁 Project Structure

```
house_price_prediction/
│
├── house_price_prediction.py   # Main script
└── README.md                   # Project documentation
```

---

## ▶️ How to Run

### 1. Clone / Download the script
```bash
git clone https://github.com/your-username/house-price-prediction.git
cd house-price-prediction
```

### 2. Install dependencies
```bash
pip install numpy pandas
```

### 3. Run the script
```bash
python house_price_prediction.py
```

### 4. Use the tool
```
Enter your choice: 1
Enter the size of your House (sq. ft.): 3000
Price for 3000 sq. ft. is ₹2200000.0
```

---

## 🌟 Key Highlights

- ✅ **No ML libraries** — regression implemented from mathematical first principles
- ✅ **Vectorised computation** — leverages NumPy/Pandas for clean, efficient formula evaluation
- ✅ **Python 3.10+ `match-case`** — modern structural pattern matching for the CLI menu
- ✅ **Reusable prediction function** — `price_predictor(size)` is modular and extensible
- ✅ **Interactive & user-friendly** — looped menu allows multiple queries in one session
- ✅ **Bridges ML theory & code** — ideal for understanding what sklearn does internally

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

---

## 💡 Learning Outcomes

By studying this project, you will understand:
- How **OLS Linear Regression** works mathematically, not just as a black box
- How to use **Pandas vectorised operations** to compute statistical formulas efficiently
- How to build a **CLI application** in Python using loops and match-case
- How to write **modular prediction functions** that can be reused or extended
- How `numpy` and `pandas` replace complex loops with concise, readable expressions

---

*This project was built to demonstrate that machine learning fundamentals can be implemented from scratch in Python — no frameworks needed, just math and code.*