from flask import Flask, render_template, request, session, redirect, url_for
from datetime import date
import os

app = Flask(__name__)
app.secret_key = 'house-price-secret-key'

@app.route('/')
def home():
    try:
        return render_template('index.html')
    except:
        return render_template('home.html')

@app.route('/form')
def form():
    return render_template('form.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        session['city'] = request.form.get('city')
        session['quality'] = request.form.get('quality')
        session['area'] = request.form.get('area')
        session['bedrooms'] = request.form.get('bedrooms')
        session['bathrooms'] = request.form.get('bathrooms')
        session['kitchen'] = request.form.get('kitchen')
        session['dining'] = request.form.get('dining')
        session['floor'] = request.form.get('floor')
        session['parking'] = request.form.get('parking')
        session['balcony'] = request.form.get('balcony')
        session['facing'] = request.form.get('facing')
        session['furnished'] = request.form.get('furnished')

        try:
            area = float(session.get('area') or 1000)
        except:
            area = 1000

        try:
            bedrooms = int(session.get('bedrooms') or 2)
        except:
            bedrooms = 2

        rates = {
            'Mumbai': 18000, 'Delhi': 12000, 'Bangalore': 9000,
            'Bengaluru': 9000, 'Pune': 8000, 'Hyderabad': 7500,
            'Chennai': 7000, 'Kolkata': 6000, 'Lucknow': 4500,
            'Jaipur': 5000, 'Ahmedabad': 5500
        }

        price = int(area * rates.get(session.get('city'), 5000))
        price = price + (bedrooms * 100000)

        session['price'] = price
        session['price_text'] = f"{price:,}"
        session['price_low'] = f"{int(price * 0.95):,}"
        session['price_high'] = f"{int(price * 1.05):,}"
        session['purchase_date'] = date.today().strftime('%d %B %Y')
        session['current_year'] = date.today().year

        return render_template('buyer_owner.html')

    return render_template('form.html')

@app.route('/buyer-owner', methods=['GET', 'POST'])
def buyer_owner():
    if request.method == 'POST':
        session['buyer_name'] = request.form.get('buyer_name') or request.form.get('name')
        session['buyer_email'] = request.form.get('buyer_email') or request.form.get('email')
        session['buyer_phone'] = request.form.get('buyer_phone') or request.form.get('phone')
        session['buyer_address'] = request.form.get('buyer_address') or request.form.get('address')
        session['purchase_date'] = date.today().strftime('%d %B %Y')
        return redirect(url_for('result'))
    return render_template('buyer_owner.html')

@app.route('/result')
def result():
    session['purchase_date'] = date.today().strftime('%d %B %Y')
    session['current_year'] = date.today().year
    return render_template('result.html')

@app.route('/confirm', methods=['GET', 'POST'])
def confirm():
    session['purchase_date'] = date.today().strftime('%d %B %Y')
    session['current_year'] = date.today().year
    return render_template('confirm.html')

@app.route('/success')
def success():
    try:
        return render_template('success.html')
    except:
        return render_template('confirm.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)