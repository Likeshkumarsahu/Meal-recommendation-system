import os
import re

import pandas as pd
from flask import Flask, render_template, request, redirect

app = Flask(__name__, template_folder='templates', static_folder='static')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Dataset selection: use MEALS_CSV env var if set, else Meals.csv if present,
# else fall back to the committed Meals_small.csv sample.
def _default_dataset() -> str:
    full = os.path.join(BASE_DIR, "Meals.csv")
    small = os.path.join(BASE_DIR, "Meals_small.csv")
    if os.path.exists(full):
        return full
    if os.path.exists(small):
        return small
    raise FileNotFoundError(
        "No dataset found. Add Meals.csv or generate Meals_small.csv "
        "with: python scripts/trim_dataset.py"
    )

CSV_PATH = os.environ.get("MEALS_CSV") or _default_dataset()
df = pd.read_csv(CSV_PATH, nrows=1000 if os.path.basename(CSV_PATH) == "Meals.csv" else None)


@app.route("/main", methods=["GET", "POST"])
def index():
    recommendation = None
    if request.method == "POST":
        try:
            # Get form inputs
            calories = float(request.form.get("calories", 0))
            fats = float(request.form.get("fats", 0))
            carbs = float(request.form.get("carbs", 0))
            fiber = float(request.form.get("fiber", 0))
            protein = float(request.form.get("protein", 0))

            # Compute similarity score
            df["score"] = ((df["Calories"] - calories)**2 +
                           (df["FatContent"] - fats)**2 +
                           (df["CarbohydrateContent"] - carbs)**2 +
                           (df["FiberContent"] - fiber)**2 +
                           (df["ProteinContent"] - protein)**2)

            best_match = df.sort_values("score").iloc[0]

            # Parse the Images field to extract first URL
            images_field = best_match["Images"]
            image_url = None
            if isinstance(images_field, str):
                images_field = images_field.strip().strip('"')
                if images_field in ("character(0)", "NULL", ""):
                    image_url = None
                elif images_field.startswith('c('):
                    urls = re.findall(r'"(https?://[^"]+)"', images_field)
                    if urls:
                        image_url = urls[0]
                else:
                    image_url = images_field
            else:
                image_url = None

            recommendation = {
                "name": best_match["Name"],
                "image_url": image_url,
                "description": best_match.get("Description", ""),
                "keywords": best_match.get("Keywords", ""),
                "recipe_category": best_match.get("RecipeCategory", ""),
                "recipe_ingredient_parts": best_match.get("RecipeIngredientParts", ""),
                "recipe_instructions": best_match.get("RecipeInstructions", "")
            }
        except Exception as e:
            print("Error processing form:", e)
            recommendation = {"error": str(e)}

    return render_template("main.html", recommendation=recommendation)

@app.route("/main.html", methods=["GET"])
def main_html():
    return render_template("main.html")

@app.route("/rules.html", methods=["GET"])
def rules():
    return render_template("rules.html")

@app.route("/", methods=["GET"])
def home():
    return render_template("nourishai.html")

@app.route("/index", methods=["GET", "POST"])
def index_redirect():
    if request.method == "POST":
        return redirect("/main", code=307)  # 307 preserves POST data
    return redirect("/main")



if __name__ == "__main__":
    app.run(debug=True)
