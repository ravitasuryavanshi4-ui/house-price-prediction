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
        return redirect(url_for('emi'))
    return render_template('buyer_owner.html')

@app.route('/emi', methods=['GET', 'POST'])
def emi():
    if request.method == 'POST':
        return redirect(url_for('result'))
    return render_template_string("""
    <body style="font-family:Arial;background:#eef0f3;margin:0;padding:28px">
    <div style="max-width:980px;margin:auto;background:#fff;border-radius:18px;box-shadow:0 6px 30px rgba(0,0,0,.12);overflow:hidden">
    <div style="display:flex;justify-content:space-between;align-items:center;padding:20px 90px;border-bottom:1px solid #e5e7eb">
    <b style="font-size:34px;color:#0b3d91">&#127968; LoanTool</b><span style="font-size:24px">&#128276; <span style="background:#64748b;color:#fff;border-radius:50%;padding:6px 13px;font-size:18px">U</span></span></div>
    <div style="padding:34px 120px 30px">
    <h1 style="margin:0;font-size:40px">&#129518; EMI Calculator</h1>
    <p id="sub" style="color:#4b5563;font-size:19px;margin:8px 0 24px"></p>
    <div style="background:#e8eefc;border-radius:14px;padding:24px 28px">
    <div style="display:flex;justify-content:space-between">
    <div><div style="color:#4b5563">Loan Amount</div><b id="loanTxt" style="font-size:24px"></b><br><input id="price" type="number" value="{{ session.price or 3000000 }}" oninput="calc()" style="width:150px;padding:6px;margin-top:8px"></div>
    <div><div style="color:#4b5563">Interest Rate</div><b style="font-size:24px">8.5%</b><br><input id="rate" type="number" step="0.1" value="8.5" oninput="calc()" style="width:90px;padding:6px;margin-top:8px"></div>
    <div><div style="color:#4b5563">Tenure</div><b style="font-size:24px">20 Years</b><br><input id="years" type="number" value="20" oninput="calc()" style="width:90px;padding:6px;margin-top:8px"></div>
    </div>
    <div style="background:#dbe7fd;border-radius:10px;padding:20px 24px;margin-top:22px">
    <div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:26px;color:#374151">Monthly EMI</span><b id="out" style="font-size:44px;color:#0b3d91"></b></div>
    <div id="detail" style="color:#374151;margin-top:8px"></div>
    </div></div>
    <h2 style="font-size:36px;margin:34px 0 6px">&#128205; Map Location</h2>
    <p style="color:#374151;font-size:18px;margin:0 0 14px">{{ session.address or session.buyer_address or '' }}{% if (session.address or session.buyer_address) and session.city %}, {% endif %}{{ session.city or 'Lucknow' }}</p>
    <iframe src="https://www.google.com/maps?q={{ session.city or 'Lucknow' }}&output=embed" style="width:100%;height:260px;border:0"></iframe>
    <div style="display:flex;gap:14px;margin:18px 0 26px">
    <span style="background:#f3f4f6;padding:10px 18px;border-radius:8px">&#127979; School &bull; 0.4 mi</span>
    <span style="background:#f3f4f6;padding:10px 18px;border-radius:8px">&#127973; Hospital &bull; 1.2 mi</span>
    <span style="background:#f3f4f6;padding:10px 18px;border-radius:8px">&#128649; Station &bull; 0.7 mi</span></div>
    <form method="POST"><button style="width:100%;background:#0b63ce;color:#fff;padding:18px;border:0;border-radius:10px;font-size:26px;font-weight:bold">Predict Price</button></form>
    <p style="text-align:center;color:#4b5563">Estimates based on current market data</p>
    </div></div>
    <script>
    function fmt(n){return Math.round(n).toLocaleString('en-IN')}
    function calc(){
      var loan=+document.getElementById('price').value;
      var r=document.getElementById('rate').value/1200;
      var n=document.getElementById('years').value*12;
      var e=loan*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1);
      document.getElementById('loanTxt').innerText='\\u20B9'+(loan/100000)+' Lakh';
      document.getElementById('sub').innerText='Loan '+(loan/100000)+' Lakh \\u2022 Interest '+document.getElementById('rate').value+'% \\u2022 '+document.getElementById('years').value+' years';
      document.getElementById('out').innerText='\\u20B9'+fmt(e);
      document.getElementById('detail').innerText='Total Payment: \\u20B9'+fmt(e*n)+' \\u2022 Total Interest: \\u20B9'+fmt(e*n-loan);
    }
    calc();
    </script></body>
    """)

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
    <body style="font-family:Arial;background:#f1f2f4;margin:0;padding:26px 40px">
    <div style="max-width:1180px;margin:auto">
    <div style="display:flex;justify-content:space-between;align-items:center;padding:6px 30px 22px">
    <b style="font-size:42px;color:#16283f">&#127968; HomeNest</b>
    <span style="font-size:19px;color:#374151">Buy &nbsp;&nbsp; Sell &nbsp;&nbsp; Rent &nbsp;&nbsp; Financing &nbsp;&nbsp; Help &nbsp;&nbsp; <span style="background:#cbd5e1;border-radius:50%;padding:8px 12px">&#128100;</span></span></div>
    <div style="background:#fff;border-radius:18px;padding:34px 70px 40px;text-align:center;box-shadow:0 6px 30px rgba(0,0,0,.10)">
    <div style="display:inline-block;transform:rotate(-7deg);border:7px solid #c81e1e;color:#c81e1e;font-family:Georgia,serif;font-size:76px;font-weight:900;letter-spacing:4px;padding:0 34px;border-radius:12px;line-height:1.15">SOLD</div>
    <div style="width:52px;height:52px;border:4px solid #22a447;color:#22a447;border-radius:50%;font-size:34px;line-height:52px;margin:14px auto 4px">&#10003;</div>
    <h1 style="font-size:46px;color:#16283f;margin:8px 0">Booking Confirmed!</h1>
    <p style="font-size:19px">Your purchase is complete. The house is now sold and no longer available.</p>
    <p style="margin-bottom:4px">Booking ID</p>
    <span style="background:#eef0f3;padding:5px 18px;border-radius:7px;font-size:18px">BK-{{ session.purchase_date[-4:] }}-87193</span>
    <div style="display:flex;gap:44px;text-align:left;margin-top:36px">
    <div style="width:47%"><div style="position:relative;overflow:hidden;border-radius:12px">
    <img src="https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=800" style="width:100%;height:300px;object-fit:cover;display:block">
    <div style="position:absolute;bottom:26px;right:-30px;transform:rotate(-24deg);background:rgba(200,30,30,.85);color:#fff;font-size:34px;font-weight:900;letter-spacing:3px;padding:6px 70px">SOLD</div></div>
    <div style="background:#f3f4f6;padding:12px 16px;border-radius:0 0 10px 10px">{{ session.address or '' }}{% if session.address and session.city %}, {% endif %}{{ session.city or 'Lucknow' }}</div></div>
    <div style="flex:1"><h2 style="font-size:28px;color:#16283f;margin-top:0">Buyer Details</h2>
    <table style="font-size:18px;line-height:2.1">
    <tr><td>Buyer Name:</td><td style="padding-left:26px">{{ session.buyer_name or session.name or '' }}</td></tr>
    <tr><td>Phone:</td><td style="padding-left:26px">{{ session.phone or session.buyer_phone or '' }}</td></tr>
    <tr><td>Address:</td><td style="padding-left:26px">{{ session.address or session.buyer_address or '' }}</td></tr>
    <tr><td>Purchase Date:</td><td style="padding-left:26px">{{ session.purchase_date }}</td></tr>
    <tr><td>Purchase Price:</td><td style="padding-left:26px">&#8377; {{ session.price_text }}</td></tr>
    </table>
    <div style="background:#fdeeda;border-radius:10px;padding:16px 20px;margin-top:14px">&#9888; <b>This house is no longer available</b><br>This property has been sold and removed from active listings.<br>It is no longer available for viewing or booking.</div>
    </div></div>
    <p style="margin-top:36px"><a href="#" onclick="window.print()" style="background:#16283f;color:#fff;padding:16px 44px;border-radius:9px;text-decoration:none;font-size:19px;margin:0 8px">&#11015; Download Receipt</a>
    <a href="/" style="background:#fff;color:#111;border:1px solid #d1d5db;padding:16px 44px;border-radius:9px;text-decoration:none;font-size:19px;margin:0 8px">Back to Home</a></p>
    </div>
    <p style="text-align:center;color:#374151;margin-top:24px">Need help? Contact our support team at <b>support@homenest.com</b> &bull; HomeNest &copy; {{ session.purchase_date[-4:] }} &bull; Privacy &bull; Terms</p>
    </div></body>
    """)

@app.route('/<page>', methods=['GET', 'POST'])
def any_page(page):
    session['purchase_date'] = date.today().strftime('%d %B %Y')
    return render_template(page + '.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
