"""Builds the site into the /docs folder as plain HTML/CSS for free static hosting."""
from flask_frozen import Freezer
from app import app

app.config["FREEZER_DESTINATION"] = "docs"
app.config["FREEZER_RELATIVE_URLS"] = True

if __name__ == "__main__":
    Freezer(app).freeze()
    print("Done. Your finished site is in the 'docs' folder.")