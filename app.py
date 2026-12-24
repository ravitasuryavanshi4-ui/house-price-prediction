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

@app.route('/form', methods=['GET', 'POST'])
def form():
    return render_template('form.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        for key in ['city','quality','area','bedrooms','bathrooms','kitchen','dining','floor','parking','balcony','facing','furnished']:
            session[key] = request.form.get(key)
        try:
            area = float(session.get('area') or 1000)
        except:
            area = 1000
        try:
            bedrooms = int(session.get('bedrooms') or 2)
        except:
            bedrooms = 2
        rates = {'Mumbai':18000,'Delhi':12000,'Bangalore':9000,'Bengaluru':9000,'Pune':8000,'Hyderabad':7500,'Chennai':7000,'Kolkata':6000,'Lucknow':4500,'Jaipur':5000,'Ahmedabad':5500}
        price = int(area * rates.get(session.get('city'), 5000)) + bedrooms * 100000
        session['price'] = price
        session['price_text'] = f"{price:,}"
        session['price_low'] = f"{int(price*0.95):,}"
        session['price_high'] = f"{int(price*1.05):,}"
        session['purchase_date'] = date.today().strftime('%d %B %Y')
        return render_template('buyer_owner.html')
    return render_template('form.html')

@app.route('/buyer-owner', methods=['GET', 'POST'])
def buyer_owner():
    if request.method == 'POST':
        for k, v in request.form.items():
            session[k] = v
        session['purchase_date'] = date.today().strftime('%d %B %Y')
        return redirect(url_for('result'))
    return render_template('buyer_owner.html')

@app.route('/result', methods=['GET', 'POST'])
def result():
    if request.method == 'POST':
        for k, v in request.form.items():
            session[k] = v
        return redirect(url_for('confirm'))
    session['purchase_date'] = date.today().strftime('%d %B %Y')
    return render_template('result.html')

@app.route('/confirm', methods=['GET', 'POST'])
def confirm():
    session['purchase_date'] = date.today().strftime('%d %B %Y')
    return render_template('confirm.html')

@app.route('/<page>', methods=['GET', 'POST'])
def any_page(page):
    session['purchase_date'] = date.today().strftime('%d %B %Y')
    return render_template(page + '.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
