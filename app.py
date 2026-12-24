from flask import Flask, render_template, render_template_string, request, session, redirect, url_for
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
    return render_template_string("""
    <body style="font-family:Arial;background:#fff;margin:0;padding:36px">
    <div style="max-width:980px;margin:auto">
    <div style="display:flex;gap:44px">
    <div style="width:46%">
    <img src="https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=800" style="width:100%;height:340px;object-fit:cover">
    <p style="text-align:center;color:#374151">Fig. 2 Purchase Report - {{ session.city or 'Lucknow' }}</p>
    </div>
    <div style="flex:1">
    <h1 style="margin:0 0 24px;font-size:34px">Purchase Report</h1>
    <p style="margin:14px 0"><b>Booking ID:</b> BK-{{ session.purchase_date[-4:] }}-87193</p>
    <p style="margin:14px 0"><b>Buyer Name:</b> {{ session.buyer_name or session.name or '' }}</p>
    <p style="margin:14px 0"><b>Phone:</b> {{ session.phone or session.buyer_phone or '' }}</p>
    <p style="margin:14px 0"><b>Address:</b> {{ session.address or session.buyer_address or '' }}</p>
    <p style="margin:14px 0"><b>Location:</b> {{ session.city or '' }}</p>
    <p style="margin:14px 0"><b>Purchase Date:</b> {{ session.purchase_date }}</p>
    <p style="margin:14px 0"><b>Purchase Price:</b> &#8377; {{ session.price_text }}</p>
    </div></div>
    <p style="text-align:center;margin-top:36px">
    <a href="#" onclick="window.print()" style="background:#1e3a5f;color:#fff;padding:12px 24px;border-radius:8px;text-decoration:none;margin:0 6px">Download Receipt</a>
    <a href="/emi" style="background:#16a34a;color:#fff;padding:12px 24px;border-radius:8px;text-decoration:none;margin:0 6px">EMI Calculator</a>
    <a href="/" style="background:#e5e7eb;color:#111;padding:12px 24px;border-radius:8px;text-decoration:none;margin:0 6px">Back to Home</a></p>
    </div></body>
    """)

@app.route('/emi', methods=['GET', 'POST'])
def emi():
    return render_template_string("""
    <body style="font-family:Arial;background:#f3f4f6;margin:0;padding:40px">
    <div style="max-width:560px;margin:auto;background:#fff;border-radius:14px;padding:36px;box-shadow:0 4px 24px rgba(0,0,0,.12)">
    <h1 style="text-align:center">EMI Calculator</h1>
    <p><b>House Price (&#8377;)</b><br><input id="price" type="number" value="{{ session.price or 4700000 }}" style="width:100%;padding:10px;margin-top:6px;box-sizing:border-box"></p>
    <p><b>Down Payment (%)</b><br><input id="down" type="number" value="20" style="width:100%;padding:10px;margin-top:6px;box-sizing:border-box"></p>
    <p><b>Interest Rate (% per year)</b><br><input id="rate" type="number" step="0.1" value="8.5" style="width:100%;padding:10px;margin-top:6px;box-sizing:border-box"></p>
    <p><b>Loan Years</b><br><input id="years" type="number" value="20" style="width:100%;padding:10px;margin-top:6px;box-sizing:border-box"></p>
    <button onclick="calc()" style="width:100%;background:#1e3a5f;color:#fff;padding:13px;border:0;border-radius:8px;font-size:16px">Calculate EMI</button>
    <h2 id="out" style="text-align:center;color:#16a34a"></h2>
    <p id="detail" style="text-align:center;color:#374151"></p>
    <p style="text-align:center"><a href="/">Back to Home</a></p>
    </div>
    <script>
    function calc(){
      var p=+document.getElementById('price').value;
      var loan=p*(1-document.getElementById('down').value/100);
      var r=document.getElementById('rate').value/1200;
      var n=document.getElementById('years').value*12;
      var e=loan*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1);
      document.getElementById('out').innerText='Monthly EMI: \\u20B9 '+Math.round(e).toLocaleString('en-IN');
      document.getElementById('detail').innerText='Loan Amount: \\u20B9 '+Math.round(loan).toLocaleString('en-IN')+' | Total Payable: \\u20B9 '+Math.round(e*n).toLocaleString('en-IN');
    }
    calc();
    </script></body>
    """)

@app.route('/<page>', methods=['GET', 'POST'])
def any_page(page):
    session['purchase_date'] = date.today().strftime('%d %B %Y')
    return render_template(page + '.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
