from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    cgpa = None
    if request.method == 'POST':
        grades = request.form.getlist('grade')
        credits = request.form.getlist('credit')

        total_credits = 0
        weighted_sum = 0

        for g, c in zip(grades, credits):
            if g and c:
                grade_point = float(g)
                credit_point = float(c)
                total_credits += credit_point
                weighted_sum += grade_point * credit_point

        if total_credits > 0:
            cgpa = round(weighted_sum / total_credits, 2)

    return render_template('index.html', cgpa=cgpa)

if __name__ == '__main__':
    app.run(debug=True)
