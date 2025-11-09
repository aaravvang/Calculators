from flask import Flask, request, render_template
from datetime import datetime, date


app = Flask(__name__)


@app.route('/')
def home():
    return render_template("home.html")


@app.route('/bmi')
def bmi_calculator():
    return render_template("bmi.html")





@app.route('/bmi_submit', methods=['POST'])
def submit():
    weight = float(request.form['weight'])
    height = float(request.form['height'])

    height = height/100
    bmi = float(weight/(height**2))

    print("Your BMI is: ", bmi)
    if(bmi<18.5):
        return f"Your BMI is: {bmi} and you are underweight"
    elif(bmi<24.9):
        return f"Your BMI is: {bmi} and you are normal"
    elif(bmi<29.9) :
        return f"Your BMI is: {bmi} and you are overweight"
    else:
        return f"Your BMI is: {bmi} and you are obese"

@app.route('/interest')
def interest_calculator():
    return render_template("interest.html")   

@app.route('/interest_submit', methods=['POST'])
def submit2():
    principal = float(request.form['Principal Amount'])
    rate = float(request.form['Rate of Interst'])
    time = float(request.form['Time'])
    rate = rate/100

    interest = (principal * rate * time) / 100

    return f"The Simple Interest is: ${interest}"


@app.route('/age')
def age_calculator():
    return render_template("age.html")

@app.route('/age_submit', methods=['POST'])
def submit3():
    birthdate = request.form["birthdate"]
    birthdate = datetime.strptime(birthdate, "%Y-%m-%d").date()
    today = datetime.today()
    years = today.year - birthdate.year
    return f"You are approximately {years} years old"


if __name__ == "__main__":
    app.run(debug=True)