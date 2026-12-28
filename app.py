from flask import Flask, render_template
app = Flask(__name__)
PLANS = [
 {"name": "Starter", "fee": 1800, "perks": ["Gym floor access", "Locker"]},
 {"name": "Active", "fee": 3200, "perks": ["Starter perks", "Group classes"]},
 {"name": "Elite", "fee": 4800, "perks": ["Active perks", "Personal coach"]},
]
TRAINERS = [("Ayesha", "Strength"), ("Bilal", "Cardio"), ("Sana", "Yoga")]
def show(page, title, **data):
 return render_template(page, title=title, **data)
@app.route("/")
def index():
 return show("index.html", "Home")
@app.route("/team")
def team():
 return show("team.html", "About Us", trainers=TRAINERS)
@app.route("/plans")
def plans():
 return show("plans.html", "Membership", plans=PLANS)
if __name__ == "__main__":
 app.run()
