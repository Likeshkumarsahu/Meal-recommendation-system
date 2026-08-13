# 🥗 NourishAI — Meal Recommendation System

A Flask-based web application that recommends personalized meals based on your daily nutritional targets (calories, fats, carbohydrates, fiber, and protein). Given your targets, the app finds the most nutritionally similar recipe from a large dataset of real Food.com meals and presents it with a photo, ingredients, and step-by-step instructions.

## ✨ Features

- **Smart meal matching** — computes the closest recipe to your nutrition profile using Euclidean-distance similarity on 5 nutritional dimensions.
- **Rich meal cards** — recommended meal rendered with photo, description, keywords, category, ingredients, and instructions.
- **Nutrition intake form** — easy input for calories, fats, carbs, fiber, and protein.
- **Modern, responsive UI** — fully redesigned homepage, recommendation page, and a "Rules for a Better Life" chart.
- **Extensible data layer** — drop in a larger recipe CSV to improve recommendation coverage (see [Using the full dataset](#-using-the-full-dataset)).

## 🧰 Tech Stack

| Layer      | Technology                        |
| ---------- | --------------------------------- |
| Backend    | Python 3, Flask                   |
| Data       | Pandas, NumPy                     |
| ML (Notebook) | scikit-learn (NearestNeighbors) |
| Frontend   | HTML5, CSS3, JavaScript (vanilla) |
| Templates  | Jinja2 (Flask)                    |

## 📁 Project Structure

```
.
├── app.py               # Flask application (routes + recommendation logic)
├── Meals_small.csv      # Committed sample dataset (5,000 rows) - repo runs out of the box
├── Meals.csv            # Full dataset (~700 MB, gitignored - add locally for more recipes)
├── Main.ipynb           # Jupyter notebook: data exploration & ML approach
├── requirements.txt     # Python dependencies
├── scripts/
│   └── trim_dataset.py  # Regenerates Meals_small.csv from Meals.csv
├── README.md
├── static/
│   ├── nourishai.css    # Homepage styles
│   └── main.js          # Mobile menu interactions
└── templates/
    ├── nourishai.html   # Homepage
    ├── main.html        # Recommendation page
    └── rules.html       # "Rules for a Better Life" chart page
```

## 🚀 Getting Started

### 1. Clone / open the project

```bash
cd "sem 4 project code"
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## 🎯 Usage

1. On the homepage, click **Get Started Free** to open the recommendation page.
2. Enter your daily targets:
   - **Calories** (kcal)
   - **Fats** (g)
   - **Carbohydrates** (g)
   - **Fiber** (g)
   - **Protein** (g)
3. Click **Get My Recommendation**.
4. View your recommended meal — photo, description, ingredients, and instructions.

### Routes

| Route          | Method | Description                              |
| -------------- | ------ | ---------------------------------------- |
| `/`            | GET    | Homepage (`nourishai.html`)              |
| `/main`        | GET/POST | Recommendation page / form submission  |
| `/main.html`   | GET    | Recommendation page (direct link)        |
| `/rules.html`  | GET    | "Rules for a Better Life" chart          |
| `/index`       | GET/POST | Redirects to `/main`                   |

## 🧪 Running the Notebook

`Main.ipynb` explores the dataset and demonstrates a `scikit-learn NearestNeighbors` approach for finding similar meals:

```bash
jupyter notebook Main.ipynb
```

## 📊 Dataset

The app picks the dataset automatically at startup:

1. The `MEALS_CSV` environment variable, if set.
2. `Meals.csv` (full dataset) if present locally.
3. `Meals_small.csv` (a committed 5,000-row sample) as a fallback so a fresh clone runs out of the box.

The full `Meals.csv` (~700 MB) is **not** committed to the repository because it exceeds GitHub's 100 MB per-file limit — it is gitignored.

To regenerate the sample dataset:

```bash
python scripts/trim_dataset.py --rows 5000
```

To use the full dataset locally, either drop `Meals.csv` next to `app.py`, or point to it explicitly:

```bash
MEALS_CSV=/path/to/Meals.csv python app.py
```

## 🧠 How It Works

1. The dataset is loaded once at startup into a Pandas `DataFrame`.
2. For a submitted nutrition profile `(calories, fats, carbs, fiber, protein)`, the app computes a score for every meal:

   ```
   score = (Calories - c)² + (FatContent - f)² + (CarbohydrateContent - ch)²
         + (FiberContent - fb)² + (ProteinContent - p)²
   ```

3. The meal with the **lowest score** (most similar) is selected.
4. The first image URL is extracted from the dataset's `Images` field (handles `c(...)` lists, bare URLs, `character(0)`, and `NULL` values) and the full meal card is rendered.

## 🤝 Credits

- **Recipe data:** Food.com recipe dataset (RecipeNLG-style CSV).
- **Author:** Likesh Kumar Sahu and Team.
