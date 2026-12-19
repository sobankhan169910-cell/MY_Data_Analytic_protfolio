"""Flask application for Soban Khan's data analytics portfolio."""

from datetime import datetime
import os
from pathlib import Path

from flask import Flask, abort, render_template

app = Flask(__name__)

PROJECTS = [
    {
        "number": "01",
        "slug": "weather-forecast-ml",
        "category": "ml",
        "category_label": "ML PROJECT",
        "title": "7-Day Weather Forecast",
        "short_title": "7-Day Weather Forecast ML App",
        "label": "ML project · Live app",
        "image": "images/weather-forecast-app.png",
        "pdf": None,
        "live_url": "https://sobank14.pythonanywhere.com/",
        "preview_label": "LIVE ML WEB APP · DEPLOYED ON PYTHONANYWHERE",
        "features_heading": "App & model features",
        "overview": (
            "An end-to-end machine learning web app that forecasts 7 days of weather "
            "from any chosen start date using autoregressive model predictions."
        ),
        "objective": (
            "Deploy a trained weather prediction model as an interactive web app "
            "that automatically engineers features from the latest dataset row and "
            "steps forward day by day to generate a 7-day outlook."
        ),
        "features": [
            "Selectable forecast start date input",
            "Autoregressive 7-day multi-step prediction pipeline",
            "Daily max/min temperature, wind speed, precipitation, and snowfall",
            "Derived weather conditions and icons per day",
            "Weekly Max vs. Min temperature trend line chart",
            "Summary stats panel (avg temp, max/min, precipitation outlook)",
        ],
        "observations": (
            "Using the latest complete dataset observation (07 December 2026) as "
            "the seed, each day's predictions feed into the next day's features. "
            "For the 08–14 Dec 2026 window, the app projects an average temperature "
            "of -4.3°C (range -12°C to 2°C), 24.7 mm total precipitation, and four "
            "snowfall days (1.6–1.9 cm)."
        ),
        "learning": (
            "Practiced packaging a trained scikit-learn/serialized model "
            "(weathermodels.pkl) with cleaned tabular data (cleaned_data.csv), "
            "building a forward-stepping prediction loop, and deploying an "
            "interactive Python web app on PythonAnywhere."
        ),
        "tools": ["Python", "Machine Learning", "Flask", "PythonAnywhere"],
    },
    {
        "number": "02",
        "slug": "monthly-habit-tracker",
        "category": "python",
        "category_label": "PYTHON · FLASK",
        "title": "Monthly Habit Tracker",
        "short_title": "Monthly Habit Tracker & Progress Dashboard",
        "label": "Python project · Live app",
        "image": "images/habit-tracker-app.png",
        "pdf": None,
        "live_url": "https://sobankhan123.pythonanywhere.com/",
        "preview_label": "LIVE PYTHON WEB APP · DEPLOYED ON PYTHONANYWHERE",
        "features_heading": "App features",
        "overview": (
            "An interactive monthly habit tracking web app built with Python, "
            "NumPy, and Flask featuring a daily matrix, progress dashboard, "
            "archived month history, and Excel export."
        ),
        "objective": (
            "Help users stay consistent by tracking daily habits across any "
            "month and year (2020–2038), reviewing weekly and monthly analytics, "
            "and saving notes and backups directly in the browser."
        ),
        "features": [
            "Interactive monthly checkbox matrix with weekday grouping",
            "Full habit management (add, inline rename, reorder, delete)",
            "Progress Dashboard with weekly breakdown & overall completion ring",
            "Best-consistency and needs-attention habit highlights",
            "Weekly notes, previous-month comparison & archived history",
            "Export backup, Excel download, and share options",
        ],
        "observations": (
            "Combines two synchronized views — a matrix-style Habit Tracker and "
            "an analytics-focused Progress Dashboard — with per-habit goals, "
            "completed/missed counters, and completion rates across every day "
            "of the selected month."
        ),
        "learning": (
            "Practiced structuring multi-view Flask applications, working with "
            "NumPy for numerical summaries, designing clean browser-persisted "
            "workflows, and deploying live on PythonAnywhere."
        ),
        "tools": ["Python", "NumPy", "Flask", "PythonAnywhere"],
    },
    {
        "number": "03",
        "slug": "result-card-generator",
        "category": "python",
        "category_label": "PYTHON · NUMPY",
        "title": "Student Result Card Generator",
        "short_title": "Student Result Card Generator",
        "label": "Python project · Local app",
        "image": "images/result-card-placeholder.png",
        "pdf": None,
        "live_url": None,
        "preview_label": "PYTHON · NUMPY · FLASK APPLICATION",
        "features_heading": "System features",
        "overview": (
            "A Python, NumPy, and Flask web application that dynamically collects "
            "student records and subject marks, validates entries, and computes "
            "totals, percentages, and PASS/FAIL results."
        ),
        "objective": (
            "Automate student result card creation with flexible subjects, "
            "institution details, and reliable NumPy-based mark validation and "
            "grading logic."
        ),
        "features": [
            "Dynamic student info & multiple institution name support",
            "Customizable subjects, obtained marks, and max marks per subject",
            "Vectorized NumPy validation (range, negative & zero checks)",
            "Automatic total marks & rounded percentage calculation",
            "Rule-based PASS / FAIL result (40% minimum per subject)",
            "In-session list of generated student result cards",
        ],
        "observations": (
            "Uses NumPy arrays (`np.array`, `np.sum`, `np.any`, `np.all`) to "
            "validate mark integrity and evaluate per-subject passing thresholds "
            "before generating each structured student result record."
        ),
        "learning": (
            "Practiced handling dynamic multi-field HTML form arrays in Flask "
            "POST requests, applying vectorized NumPy checks for clean error "
            "handling, and rendering structured academic summaries."
        ),
        "tools": ["Python", "NumPy", "Flask"],
    },
    {
        "number": "04",
        "slug": "gb-tour-cost-estimator",
        "category": "python",
        "category_label": "AI-ASSISTED · FLASK",
        "title": "Gilgit-Baltistan Tour Cost Estimator",
        "short_title": "Gilgit-Baltistan Tour Cost Estimator",
        "label": "AI-assisted web app · Flask API",
        "image": "images/gb-tour-placeholder.png",
        "pdf": None,
        "live_url": None,
        "preview_label": "AI-ASSISTED PYTHON · NUMPY · FLASK WEB APP & JSON API",
        "features_heading": "App & API features",
        "overview": (
            "An AI-assisted Flask & NumPy web application and JSON API that "
            "estimates total and per-person tour costs for Gilgit-Baltistan with "
            "category breakdowns, historical price ranges, and trend forecasts."
        ),
        "objective": (
            "Demonstrate building complete, structured, tested Python & Flask "
            "websites with AI assistance — combining clean web UX, a REST-style "
            "`/api/estimate` endpoint, and vectorized NumPy analytics."
        ),
        "features": [
            "Itemized breakdown: Hotel, Transport, Food, Guide & Permits",
            "2D NumPy pricing matrix with season multipliers & group discounts",
            "Historical market percentiles (P25 Low, P50 Median, P75 High)",
            "Linear trend forecast using numpy.polyfit & numpy.polyval",
            "Programmatic JSON API endpoint (POST /api/estimate)",
            "Automated pytest unit & integration test suite",
        ],
        "observations": (
            "Applies vectorized broadcasting over a CSV-backed 2D pricing matrix "
            "(Budget, Standard, Luxury tiers), a 10% discount for groups of 5+, "
            "and historical trip regression (`price = slope × days + intercept`) "
            "with structured input validation and error handling."
        ),
        "learning": (
            "Practiced combining AI-assisted development workflows with Python, "
            "Flask, NumPy matrix calculations, JSON API design, modular project "
            "architecture, and automated testing with pytest."
        ),
        "tools": ["Python", "Flask", "NumPy", "pytest", "AI-Assisted"],
    },
    {
        "number": "05",
        "slug": "sales-profit-analysis",
        "category": "data-analysis",
        "category_label": "POWER BI",
        "title": "Sales & Profit Analysis",
        "short_title": "Sales and Profit Analysis Dashboard",
        "label": "Practice project",
        "image": "images/sales-profit-dashboard.png",
        "pdf": "pdfs/sales-profit-analysis.pdf",
        "live_url": None,
        "preview_label": "DASHBOARD PREVIEW · RENDERED FROM PDF",
        "features_heading": "Dashboard features",
        "overview": (
            "A Power BI practice dashboard exploring how sales, profit, and units "
            "sold vary across countries and products."
        ),
        "objective": (
            "Explore sales and profitability across countries and products, and "
            "understand how different products and markets contribute to overall sales."
        ),
        "features": [
            "Sales and profit by country",
            "Units sold by country",
            "Sales and units sold by product",
            "Sales and profit comparison",
            "Sales trends across years",
        ],
        "observations": (
            "The report is structured to compare country- and product-level measures "
            "and to explore changes across years. No commercial conclusions or "
            "verified business results are claimed."
        ),
        "learning": (
            "Practiced organizing related sales measures into a single report and "
            "using geographic, product, and time-based views to explore the same dataset."
        ),
        "tools": ["Power BI"],
    },
    {
        "number": "06",
        "slug": "superstore-analysis",
        "category": "data-analysis",
        "category_label": "POWER BI",
        "title": "Superstore Sales & Profit",
        "short_title": "Superstore Sales and Profit Analysis Dashboard",
        "label": "Practice project",
        "image": "images/superstore-dashboard.png",
        "pdf": "pdfs/superstore-sales-profit.pdf",
        "live_url": None,
        "preview_label": "DASHBOARD PREVIEW · RENDERED FROM PDF",
        "features_heading": "Dashboard features",
        "overview": (
            "A Power BI learning project focused on category and sub-category "
            "sales, quantity, and profitability over time."
        ),
        "objective": (
            "Explore category-level and sub-category-level sales and profitability "
            "to identify differences in performance."
        ),
        "features": [
            "Sales by category",
            "Quantity by category",
            "Profit by category",
            "Profit by sub-category",
            "Sales over order dates",
            "Overall category profit distribution",
        ],
        "observations": (
            "The dashboard brings category and sub-category measures together so "
            "they can be compared alongside order-date trends. No verified business "
            "impact or unsupported numeric findings are presented."
        ),
        "learning": (
            "Practiced comparing measures at multiple levels of detail and arranging "
            "time-based and category-based views into one report."
        ),
        "tools": ["Power BI"],
    },
]

PROJECT_CATEGORIES = [
    {
        "id": "ml",
        "eyebrow": "01 · MACHINE LEARNING",
        "title": "ML Projects",
        "description": "Trained models and live machine learning web applications.",
    },
    {
        "id": "python",
        "eyebrow": "02 · PYTHON DEVELOPMENT",
        "title": "Python Projects",
        "description": "Python scripts, automation, and web tools built for learning and utility.",
    },
    {
        "id": "data-analysis",
        "eyebrow": "03 · DATA ANALYSIS & DASHBOARDS",
        "title": "Data Analysis Dashboards",
        "description": "Power BI dashboard practice projects exploring sales, products, and profitability.",
    },
]

SKILL_GROUPS = [
    {"name": "Programming", "skills": ["Python", "Flask"]},
    {
        "name": "Machine learning",
        "skills": [
            "Scikit-learn",
            "Linear Regression",
            "Logistic Regression",
            "LightGBM",
            "XGBoost",
        ],
    },
    {
        "name": "Data analysis",
        "skills": ["Pandas", "NumPy", "Data cleaning", "Data analysis"],
    },
    {
        "name": "Visualization",
        "skills": ["Power BI", "Matplotlib", "Seaborn"],
    },
    {"name": "Tools & workflow", "skills": ["SQL · learning", "Git", "GitHub"]},
]

SERVICES = [
    "Data cleaning",
    "Exploratory data analysis",
    "Excel / CSV data processing",
    "Power BI dashboard development",
    "Business data visualization",
    "ML model training (LightGBM, XGBoost, Linear & Logistic Regression)",
    "Python automation",
    "AI-assisted Flask & Python websites",
]


HERO_ROLES = [
    "Python Developer",
    "ML Engineer",
    "Data Analyst",
]


@app.context_processor
def inject_site_details():
    """Make shared profile details and the current year available to templates."""
    return {
        "current_year": datetime.now().year,
        "hero_roles": HERO_ROLES,
        "hero_title": f"{', '.join(HERO_ROLES[:-1])} & {HERO_ROLES[-1]}",
        "github_url": "https://github.com/sobankhan169910-cell",
        "email_address": "sobankbai@gmail.com",
        "whatsapp_number": "03555282740",
        "whatsapp_url": "https://wa.me/923555282740",
    }


@app.get("/")
def home():
    image_directory = Path(app.static_folder) / "images"
    projects = [
        {
            **project,
            "image_available": (image_directory / project["image"].split("/")[-1]).is_file(),
            "pdf_available": bool(project["pdf"]) and (Path(app.static_folder) / project["pdf"]).is_file(),
        }
        for project in PROJECTS
    ]
    project_categories = [
        {
            **category,
            "projects": [item for item in projects if item["category"] == category["id"]],
        }
        for category in PROJECT_CATEGORIES
    ]
    return render_template(
        "index.html",
        projects=projects,
        project_categories=project_categories,
        skill_groups=SKILL_GROUPS,
        skill_count=sum(len(group["skills"]) for group in SKILL_GROUPS),
        max_skill_group_size=max(len(group["skills"]) for group in SKILL_GROUPS),
        services=SERVICES,
        profile_image_available=(image_directory / "profile.png").is_file(),
    )


@app.get("/projects/<slug>")
def project_detail(slug):
    project = next((item for item in PROJECTS if item["slug"] == slug), None)
    if project is None:
        abort(404)

    image_path = Path(app.static_folder) / "images" / project["image"].split("/")[-1]
    pdf_available = bool(project["pdf"]) and (Path(app.static_folder) / project["pdf"]).is_file()
    return render_template(
        "project.html",
        project={
            **project,
            "image_available": image_path.is_file(),
            "pdf_available": pdf_available,
        },
    )


if __name__ == "__main__":
    app.run(
        host=os.environ.get("HOST", "0.0.0.0"),
        port=int(os.environ.get("PORT", "5000")),
        debug=os.environ.get("FLASK_DEBUG", "").lower() in {"1", "true"},
    )
