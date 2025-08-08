import pickle
from flask import Flask, request, render_template
import joblib

app = Flask(__name__)
model = joblib.load("model_predict")

@app.route('/')
def hello():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def get_value():
    try:
        years = int(request.form.get('years', 0)) 
        km = int(request.form.get('km', 0))
        rating = int(request.form.get('rating', 0))
        condition = int(request.form.get('condition', 0))
        predict_value = model.predict([[years, km, rating, condition]])
        
        return render_template('results.html', prediction=predict_value[0])
    except Exception as e:
        error_message = f"Error: {e}. Please check your input values."
        return render_template('results.html', prediction=error_message)

if __name__ == "__main__":
    app.run()
