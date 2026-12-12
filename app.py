from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = 'house123'

@app.route('/')
def home():
    return render_template('index.html')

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
        session['furnished'] = request.form.get('furnished')
        session['facing'] = request.form.get('facing')
        return render_template('buyer_owner.html')
    return render_template('form.html')

@app.route('/buyer-owner', methods=['GET', 'POST'])
def buyer_owner():
    if request.method == 'POST':
        session['buyer_name'] = request.form.get('buyer_name')
        session['buyer_phone'] = request.form.get('buyer_phone')
        session['buyer_aadhar'] = request.form.get('buyer_aadhar')
        session['buyer_address'] = request.form.get('buyer_address')
        session['owner_name'] = request.form.get('owner_name')
        session['owner_phone'] = request.form.get('owner_phone')
        session['owner_address'] = request.form.get('owner_address')
        session['owner_aadhar'] = request.form.get('owner_aadhar')
        return render_template('construction.html')
    return render_template('buyer_owner.html')

@app.route('/construction', methods=['GET', 'POST'])
def construction():
    if request.method == 'POST':
        return render_template('emi.html')
    return render_template('construction.html')

@app.route('/emi', methods=['GET', 'POST'])
def emi():
    if request.method == 'POST':
        return render_template('result.html')
    return render_template('emi.html')

@app.route('/result', methods=['GET', 'POST'])
def result():
    if request.method == 'POST':
        return render_template('confirm.html')
    return render_template('result.html')

@app.route('/confirm')
def confirm():
    return render_template('confirm.html')

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)