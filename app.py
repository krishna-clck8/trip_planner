from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', trip_data=None)

@app.route('/plan_trip', methods=['POST'])
def plan_trip():
    destination = request.form.get('destination')
    travelers = request.form.get('travelers')
    days = request.form.get('days')
    budget = request.form.get('budget')
    interests = request.form.get('interests')

    try:
        days_int = int(days)
        budget_float = float(budget)
        if days_int <= 0:
            daily_budget = "N/A (Number of days must be greater than 0)"
        else:
            daily_budget = f"${budget_float / days_int:.2f}"
    except (ValueError, TypeError):
        daily_budget = "N/A (Invalid input for budget or days)"

    trip_data = {
        'destination': destination,
        'travelers': travelers,
        'days': days,
        'budget': f"${budget}",
        'interests': interests,
        'daily_budget': daily_budget
    }

    return render_template('index.html', trip_data=trip_data)

if __name__ == '__main__':
    app.run(debug=True)