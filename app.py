from flask import Flask,render_template,render_template_string,request,session,redirect,url_for
from datetime import date
import os
app=Flask(__name__);app.secret_key='house-price-secret-key'
@app.route('/')
def home():
 try:return render_template('index.html')
 except:return render_template('home.html')
@app.route('/form',methods=['GET','POST'])
def form():return render_template('form.html')
@app.route('/predict',methods=['GET','POST'])
def predict():
 if request.method=='POST':
  for k in ['city','quality','area','bedrooms','bathrooms','kitchen','dining','floor','parking','balcony','facing','furnished']:session[k]=request.form.get(k)
  try:area=float(session.get('area') or 1000)
  except:area=1000
  try:bed=int(session.get('bedrooms') or 2)
  except:bed=2
  rates={'Mumbai':18000,'Delhi':12000,'Bangalore':9000,'Bengaluru':9000,'Pune':8000,'Hyderabad':7500,'Chennai':7000,'Kolkata':6000,'Lucknow':4500,'Jaipur':5000,'Ahmedabad':5500}
  price=int(area*rates.get(session.get('city'),5000))+bed*100000
  session['price']=price;session['price_text']=f"{price:,}";session['price_low']=f"{int(price*.95):,}";session['price_high']=f"{int(price*1.05):,}"
  session['purchase_date']=date.today().strftime('%d %B %Y')
  return render_template('buyer_owner.html')
 return render_template('form.html')
@app.route('/buyer-owner',methods=['GET','POST'])
def buyer_owner():
 if request.method=='POST':
  for k,v in request.form.items():session[k]=v
  session['purchase_date']=date.today().strftime('%d %B %Y');return redirect(url_for('construction'))
 return render_template('buyer_owner.html')
@app.route('/construction',methods=['GET','POST'])
@app.route('/construction-details',methods=['GET','POST'])
def construction():
 if request.method=='POST':
  for k,v in request.form.items():session[k]=v
  return redirect(url_for('emi'))
 for name in ['construction.html','construction_details.html','construction-details.html','details.html']:
  try:return render_template(name)
  except:pass
 return render_template_string(CONSTRUCTION)
@app.route('/emi',methods=['GET','POST'])
def emi():
 if request.method=='POST':return redirect(url_for('result'))
 return render_template_string(EMI)
@app.route('/result',methods=['GET','POST'])
def result():
 if request.method=='POST':
  for k,v in request.form.items():session[k]=v
  return redirect(url_for('confirm'))
 session['purchase_date']=date.today().strftime('%d %B %Y');return render_template('result.html')
@app.route('/confirm',methods=['GET','POST'])
def confirm():
 session['purchase_date']=date.today().strftime('%d %B %Y');return render_template_string(SOLD)
@app.route('/<page>',methods=['GET','POST'])
def any_page(page):
 if request.method=='POST':
  for k,v in request.form.items():session[k]=v
  if 'construction' in page:return redirect(url_for('emi'))
 session['purchase_date']=date.today().strftime('%d %B %Y');return render_template(page+'.html')
CONSTRUCTION="""<body style="font-family:Arial;background:#eef0f3;margin:0;padding:28px"><form method="POST" style="max-width:760px;margin:auto;background:#fff;border-radius:18px;padding:34px 44px;box-shadow:0 6px 30px rgba(0,0,0,.12)"><h1 style="color:#0b3d91">&#127959; Construction Details</h1><p style="color:#4b5563">Ghar ki construction ki jaankari bharo</p><p>Construction Quality<br><select name="quality" style="width:100%;padding:13px;margin-top:6px"><option>Standard</option><option>Premium</option><option>Luxury</option><option>Basic</option></select></p><p>Year Built<br><input name="year_built" type="number" placeholder="2020" style="width:100%;padding:13px;margin-top:6px"></p><p>Total Floors<br><input name="total_floors" type="number" placeholder="2" style="width:100%;padding:13px;margin-top:6px"></p><p>Construction Type<br><select name="construction_type" style="width:100%;padding:13px;margin-top:6px"><option>RCC Frame</option><option>Brick</option><option>Load Bearing</option></select></p><p>Renovation<br><select name="renovation" style="width:100%;padding:13px;margin-top:6px"><option>No</option><option>Yes</option></select></p><button style="width:100%;background:#0b63ce;color:#fff;padding:17px;border:0;border-radius:10px;font-size:22px;font-weight:bold">Next: EMI Calculator</button></form></body>"""
EMI="""<body style="font-family:Arial;background:#eef0f3;margin:0;padding:28px"><div style="max-width:980px;margin:auto;background:#fff;border-radius:18px;box-shadow:0 6px 30px rgba(0,0,0,.12);overflow:hidden"><div style="display:flex;justify-content:space-between;padding:20px 90px;border-bottom:1px solid #e5e7eb"><b style="font-size:34px;color:#0b3d91">&#127968; LoanTool</b><span>&#128276; U</span></div><div style="padding:34px 120px"><h1 style="font-size:40px;margin:0">&#129518; EMI Calculator</h1><p id="sub" style="color:#4b5563;font-size:19px"></p><div style="background:#e8eefc;border-radius:14px;padding:24px"><div style="display:flex;justify-content:space-between"><div>Loan Amount<br><b id="loanTxt" style="font-size:24px"></b><br><input id="price" type="number" value="{{session.price or 3000000}}" oninput="calc()"></div><div>Interest Rate<br><b style="font-size:24px">8.5%</b><br><input id="rate" type="number" step="0.1" value="8.5" oninput="calc()"></div><div>Tenure<br><b style="font-size:24px">20 Years</b><br><input id="years" type="number" value="20" oninput="calc()"></div></div><div style="background:#dbe7fd;border-radius:10px;padding:20px;margin-top:20px"><div style="display:flex;justify-content:space-between"><span style="font-size:26px">Monthly EMI</span><b id="out" style="font-size:44px;color:#0b3d91"></b></div><div id="detail"></div></div></div><h2 style="font-size:36px">&#128205; Map Location</h2><p style="font-size:19px">{{session.address or session.buyer_address or ''}}{% if (session.address or session.buyer_address) and session.city %}, {% endif %}{{session.city or 'Lucknow'}}</p><div style="position:relative"><img src="https://images.unsplash.com/photo-1524661136-423995f22d0b?w=1000" style="width:100%;height:240px;object-fit:cover"><div style="position:absolute;bottom:12px;left:12px;background:#fff;padding:8px 14px;border-radius:8px;font-weight:bold">&#128205; {{session.city or 'Lucknow'}}</div></div><p><span style="background:#f3f4f6;padding:10px 18px;border-radius:8px">&#127979; School 0.4 mi</span> <span style="background:#f3f4f6;padding:10px 18px;border-radius:8px">&#127973; Hospital 1.2 mi</span> <span style="background:#f3f4f6;padding:10px 18px;border-radius:8px">&#128649; Station 0.7 mi</span></p><form method="POST"><button style="width:100%;background:#0b63ce;color:#fff;padding:18px;border:0;border-radius:10px;font-size:26px;font-weight:bold">Predict Price</button></form><p style="text-align:center;color:#4b5563">Estimates based on current market data</p></div></div><script>function fmt(n){return Math.round(n).toLocaleString('en-IN')}function calc(){var loan=+price.value,r=rate.value/1200,n=years.value*12,e=loan*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1);loanTxt.innerText='\\u20B9'+loan/100000+' Lakh';sub.innerText='Loan '+loan/100000+' Lakh \\u2022 Interest '+rate.value+'% \\u2022 '+years.value+' years';out.innerText='\\u20B9'+fmt(e);detail.innerText='Total Payment: \\u20B9'+fmt(e*n)+' \\u2022 Total Interest: \\u20B9'+fmt(e*n-loan)}calc()</script></body>"""
SOLD="""<body style="font-family:Arial;background:#f1f2f4;margin:0;padding:26px 40px"><div style="max-width:1180px;margin:auto"><div style="display:flex;justify-content:space-between;padding:6px 30px 22px"><b style="font-size:42px;color:#16283f">&#127968; HomeNest</b><span>Buy &nbsp; Sell &nbsp; Rent &nbsp; Financing &nbsp; Help</span></div><div style="background:#fff;border-radius:18px;padding:34px 70px;text-align:center;box-shadow:0 6px 30px rgba(0,0,0,.1)"><div style="display:inline-block;transform:rotate(-7deg);border:7px solid #c81e1e;color:#c81e1e;font-family:Georgia;font-size:76px;font-weight:900;padding:0 34px;border-radius:12px">SOLD</div><div style="width:52px;height:52px;border:4px solid #22a447;color:#22a447;border-radius:50%;font-size:34px;line-height:52px;margin:14px auto">&#10003;</div><h1 style="font-size:46px;color:#16283f">Booking Confirmed!</h1><p>Your purchase is complete. The house is now sold and no longer available.</p><p>Booking ID<br><span style="background:#eef0f3;padding:5px 18px;border-radius:7px">BK-{{session.purchase_date[-4:]}}-87193</span></p><div style="display:flex;gap:44px;text-align:left;margin-top:30px"><div style="width:47%"><div style="position:relative;overflow:hidden;border-radius:12px"><img src="https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=800" style="width:100%;height:300px;object-fit:cover"><div style="position:absolute;bottom:26px;right:-30px;transform:rotate(-24deg);background:rgba(200,30,30,.85);color:#fff;font-size:34px;font-weight:900;padding:6px 70px">SOLD</div></div><div style="background:#f3f4f6;padding:12px">{{session.address or ''}}{% if session.address and session.city %}, {% endif %}{{session.city or 'Lucknow'}}</div></div><div style="flex:1"><h2>Buyer Details</h2><table style="font-size:18px;line-height:2.1"><tr><td>Buyer Name:</td><td>{{session.buyer_name or session.name or ''}}</td></tr><tr><td>Phone:</td><td>{{session.phone or session.buyer_phone or ''}}</td></tr><tr><td>Address:</td><td>{{session.address or session.buyer_address or ''}}</td></tr><tr><td>Purchase Date:</td><td>{{session.purchase_date}}</td></tr><tr><td>Purchase Price:</td><td>&#8377; {{session.price_text}}</td></tr></table><div style="background:#fdeeda;border-radius:10px;padding:16px">&#9888; <b>This house is no longer available</b><br>This property has been sold and removed from active listings.</div></div></div><p><a href="#" onclick="window.print()" style="background:#16283f;color:#fff;padding:16px 44px;border-radius:9px;text-decoration:none">&#11015; Download Receipt</a> <a href="/" style="border:1px solid #d1d5db;padding:16px 44px;border-radius:9px;text-decoration:none;color:#111">Back to Home</a></p></div><p style="text-align:center">Need help? <b>support@homenest.com</b> &bull; HomeNest &copy; {{session.purchase_date[-4:]}}</p></div></body>"""
if __name__=='__main__':app.run(host='0.0.0.0',port=int(os.environ.get('PORT',5000)))
