from flask import Flask, render_template

app = Flask(__name__)



# ---- Edit everything about your site here ---- #

SITE = {
    "name":"Hollowwhite Labs",
    "headline":"Software that just works.",
    "intro":"Your ideas built right... We design and build websites, web apps, mobile applications and online stores for businesses and startups.",
    "email":"joshuagodwin678@gmail.com",
    "url": "https://hollowwhite22.github.io/Portfolio",
}

PROJECTS = [
    {"name": "trocavo", "type": "Software Review & Discovery Site", "result": "AI Tools Directory", "stack": "Django, PostgreSQL, Pillow", "image": "trocavo.webp", "bg": "#14213d", "fg": "#ffffff", "url": "https://www.trocavo.com"},
    {"name": "Hollowwhite Labs", "type": "Portfolio Website", "result": "Website Showcase", "stack": "Flask", "image": "hollowwhite-labs.webp", "bg":"#14213d", "fg": "#ffffff", "url": "https://hollowwhite22.github.io/Portfolio"},
]

SERVICES = [
    ("Websites", "Clear, responsive sites that explain what you do and make it easy to get in touch.", "website"),
    ("Web apps", "Dashboards, portals and booking tools built with Python, JavaScript and modern frameworks.", "webapp"),
    ("Online stores", "Shops with secure payments, inventory access & audit, and delivery set up so you can start selling.", "store"),
    ("Care plans", "Hosting, updates, backups and fixes after launch, for a fixed monthly price.", "care"),
]

PROCESS = [
    ("Talk", "A free call to understand your business, goals and budget."),
    ("Design", "We share a design for you to review before any code is written."),
    ("Build", "We build in short steps and keep clients updated regularly."),
    ("Launch", "We test, go live and train you to manage your content."),
]

TECH = ["Python", "Django", "Flask", "PostgreSQL", "JavaScript", "HTML & CSS"]

@app.route("/")
def home():
    return render_template("index.html", site=SITE, projects=PROJECTS, services=SERVICES, process=PROCESS, tech=TECH)

@app.route("/thanks.html")
def thanks():
    return render_template("thanks.html", site=SITE)

if __name__ == "__main__":
    app.run(debug=True)