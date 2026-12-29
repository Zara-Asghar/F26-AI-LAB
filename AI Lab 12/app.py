
import joblib
from flask import Flask, render_template, request

app = Flask(__name__)

# Load trained Iris model
model = joblib.load('iris_model.pkl')


@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    error = None

    if request.method == 'POST':
        try:
            sepal_length = float(request.form['sepal_length'])
            sepal_width = float(request.form['sepal_width'])
            petal_length = float(request.form['petal_length'])
            petal_width = float(request.form['petal_width'])

            values = [[
                sepal_length,
                sepal_width,
                petal_length,
                petal_width
            ]]

            prediction = model.predict(values)[0]

        except (ValueError, TypeError):
            error = "Please enter valid numeric values."

    return render_template(
        'index.html',
        prediction=prediction,
        error=error
    )


if __name__ == '__main__':
    app.run(debug=True)
