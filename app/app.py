from flask import Flask, render_template

from app.database import load_passenger_data

app = Flask(__name__, template_folder="templates", static_folder="static")


@app.route("/")
def home():
    passengers = load_passenger_data()

    total_passengers = len(passengers)
    avg_satisfaction = round(
        sum(float(p["satisfaction_score"]) for p in passengers) / total_passengers,
        2,
    ) if total_passengers else 0
    avg_wait_time = round(
        sum(float(p["wait_time_minutes"]) for p in passengers) / total_passengers,
        2,
    ) if total_passengers else 0
    on_time_rate = round(
        sum(1 for p in passengers if p["on_time_rate"] == "Yes") / total_passengers * 100,
        2,
    ) if total_passengers else 0

    stats = {
        "total_passengers": total_passengers,
        "avg_satisfaction": avg_satisfaction,
        "avg_wait_time": avg_wait_time,
        "on_time_rate": on_time_rate,
    }

    return render_template("index.html", passengers=passengers, stats=stats)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
