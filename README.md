# NourishAI — Meal Recommendation System

NourishAI is a Flask-based meal recommendation web application. It recommends a recipe based on the user's daily nutritional requirements such as calories, fat, carbohydrates, fiber, and protein.

The application compares the nutritional values entered by the user with recipes available in the dataset and selects the recipe that is closest to the given requirements.

## Features

* Enter daily nutritional requirements.
* Find a recipe based on calories, fat, carbohydrates, fiber, and protein.
* Display the recommended recipe with:

  * Recipe name
  * Image
  * Description
  * Ingredients
  * Cooking instructions
  * Keywords and category
* Simple and responsive web interface.
* Uses a sample dataset so the project can be run without downloading the complete dataset.
* Supports the larger Food.com recipe dataset when available.

## Technologies Used

| Part             | Technology              |
| ---------------- | ----------------------- |
| Backend          | Python, Flask           |
| Data Processing  | Pandas, NumPy           |
| Machine Learning | scikit-learn            |
| Frontend         | HTML, CSS, JavaScript   |
| Template Engine  | Jinja2                  |
| Dataset          | Food.com recipe dataset |

## Project Structure

```text
.
├── app.py
├── Meals_small.csv
├── Meals.csv
├── Main.ipynb
├── requirements.txt
├── README.md
├── scripts/
│   └── trim_dataset.py
├── static/
│   ├── nourishai.css
│   └── main.js
└── templates/
    ├── nourishai.html
    ├── main.html
    └── rules.html
```

### Important Files

**app.py**
Contains the Flask application, routes, data loading, and meal recommendation logic.

**Meals_small.csv**
A smaller version of the dataset containing 5,000 recipes. It is included in the repository so that the application can be run directly after cloning the project.

**Meals.csv**
The complete recipe dataset. It is not included in the repository because of its large file size.

**Main.ipynb**
Jupyter Notebook used for exploring the dataset and testing the recommendation approach.

**trim_dataset.py**
Script used to create a smaller dataset from the complete dataset.

## How to Run the Project

### 1. Clone the repository

Open a terminal and move to the project directory.

```bash
cd "sem 4 project code"
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it using:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

### 4. Start the Flask application

```bash
python app.py
```

The application will normally be available at:

```text
http://127.0.0.1:5000
```

Open this address in a web browser.

## How to Use

1. Open the homepage.
2. Click **Get Started Free**.
3. Enter the required nutritional values:

   * Calories
   * Fat
   * Carbohydrates
   * Fiber
   * Protein
4. Click **Get My Recommendation**.
5. The application finds the recipe with nutritional values closest to the values entered.
6. The selected recipe is displayed with its ingredients, image, description, and instructions.

## Application Routes

| Route         | Method    | Purpose                                                           |
| ------------- | --------- | ----------------------------------------------------------------- |
| `/`           | GET       | Displays the homepage                                             |
| `/main`       | GET, POST | Displays the recommendation page and processes the nutrition form |
| `/main.html`  | GET       | Opens the recommendation page                                     |
| `/rules.html` | GET       | Displays the "Rules for a Better Life" page                       |
| `/index`      | GET, POST | Redirects to the recommendation page                              |

## Recommendation Method

The recommendation is based on the nutritional values of each recipe.

The application considers five values:

```text
Calories
Fat
Carbohydrates
Fiber
Protein
```

When the user submits their requirements, the application calculates the difference between the user's values and the nutritional values of every recipe.

The current implementation uses the following squared-distance calculation:

```text
score =
    (Calories - target_calories)²
    + (FatContent - target_fat)²
    + (CarbohydrateContent - target_carbohydrates)²
    + (FiberContent - target_fiber)²
    + (ProteinContent - target_protein)²
```

The recipe with the lowest score is selected as the recommendation.

In the notebook, `scikit-learn`'s `NearestNeighbors` approach is also explored for finding similar recipes.

## Dataset

The project uses recipe data based on the Food.com recipe dataset.

There are two dataset options:

```text
Meals_small.csv
Meals.csv
```

The application checks for the dataset in the following order:

1. `MEALS_CSV` environment variable, if provided.
2. `Meals.csv`, if it exists in the project directory.
3. `Meals_small.csv` as the default dataset.

This allows the project to work with the smaller dataset while also supporting the complete dataset.

### Using the Full Dataset

The complete dataset is approximately 700 MB, so it is not stored in the GitHub repository.

If you have the complete dataset, place it in the same directory as `app.py`:

```text
project/
├── app.py
├── Meals.csv
└── ...
```

You can also specify its location using the `MEALS_CSV` environment variable.

For example:

```bash
MEALS_CSV=/path/to/Meals.csv python app.py
```

On Windows, the syntax can be adjusted according to the location of the file.

## Creating the Smaller Dataset

If the complete `Meals.csv` file is available, the smaller dataset can be generated using:

```bash
python scripts/trim_dataset.py --rows 5000
```

This creates a 5,000-row dataset that can be used for testing and development.

## Image Handling

Recipe images are stored in the dataset's `Images` field.

The application extracts the first available image URL from this field. It also handles cases where the field contains:

* A list of image URLs
* `c(...)` formatted values
* A direct URL
* `character(0)`
* `NULL` or missing values

This prevents invalid image values from causing problems when displaying a recipe.

## Jupyter Notebook

The `Main.ipynb` notebook contains the initial data analysis and recommendation experiments.

To open the notebook:

```bash
jupyter notebook Main.ipynb
```

The notebook can be used to understand the dataset and test the machine learning approach separately from the Flask application.

## Future Improvements

Some possible improvements for the project are:

* Add user login and profiles.
* Store users' nutrition requirements.
* Add multiple meal recommendations instead of only one.
* Add breakfast, lunch, dinner, and snack categories.
* Add filters for vegetarian and non-vegetarian meals.
* Improve the recommendation algorithm using normalized nutritional values.
* Add calorie and nutrient limits instead of only similarity matching.
* Add a database for storing users and recipes.
* Deploy the application online.
* Add a nutrition dashboard showing daily requirements and recommended meals.

## Project Team

**Author:** Likesh Kumar Sahu and Team

## Project Purpose

This project was developed as a meal recommendation system to explore how data processing, similarity-based recommendation, and web application development can be combined into a single application.

The main idea is to make it easier for users to find recipes that are closer to their daily nutritional requirements.
