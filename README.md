# 📊 Sales Dashboard

A modern, high-performance interactive Sales Dashboard built with **Streamlit**, **Pandas**, and **Plotly**. This application showcases sales metrics, trends, product performance, and regional sales distribution with a sleek dark-themed interface.

---

## ✨ Features

- **Sleek UI Design:** Built with a curated dark color palette, modern typography ([Inter](https://fonts.google.com/specimen/Inter) font from Google Fonts), custom KPI cards, and smooth hover effects.
- **Dynamic KPI Metrics:** Tracks *Total Revenue*, *Total Profit*, *Total Orders*, and *Profit Margin* with period-over-period comparisons (delta percentage indicators).
- **Interactive Data Visualizations:**
  - 📈 **Sales Trends:** Unified line-and-marker chart showing Revenue vs. Profit.
  - 🌍 **Regional Breakdown:** Horizontal bar chart highlighting performance across geographic regions.
  - 🏆 **Top Products:** Gradient-coded chart displaying top-performing products.
  - 🍩 **Category Mix:** Interactive donut chart showcasing profit distribution.
- **Granular Filtering:** Sidebar controls to filter data by date range, regions, product categories, and specific products.

---

## 🛠️ Tech Stack & Dependencies

- [Python](https://www.python.org/) (>= 3.9 recommended)
- [Streamlit](https://streamlit.io/) — Application framework
- [Plotly](https://plotly.com/) — Interactive plotting library
- [Pandas](https://pandas.pydata.org/) — Data manipulation
- [Numpy](https://numpy.org/) — Numerical operations

---

## 🚀 Getting Started

Ensure you have Python installed, or use **`uv`** (a fast Python package installer and resolver) to manage execution.

### Option A: Run with `uv` (Recommended)

If you have `uv` installed, you can run the application directly without manual virtualenv setup or package installation:

```bash
uv run streamlit run app.py
```

### Option B: Standard Python & `pip`

1. **Clone or navigate** to the project directory:
   ```bash
   cd Demo
   ```

2. **Create and activate a virtual environment** (optional but recommended):
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the application:**
   ```bash
   streamlit run app.py
   ```

---

## 📂 Project Structure

- `app.py` — Main Streamlit application containing data generation, custom CSS styling, layout structure, and visualization definitions.
- `requirements.txt` — List of Python dependencies.
- `README.md` — This documentation file.
