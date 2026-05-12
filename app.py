from flask import Flask, render_template, jsonify
import pandas as pd

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv"
    df = pd.read_csv(url)
    # คำนวณค่าเฉลี่ยแยกตามสายพันธุ์
    df2 = df.groupby('species')['body_mass_g'].mean()
    # แปลงเป็น Dictionary เพื่อส่งให้ JavaScript
    return jsonify(df2.to_dict())

if __name__ == '__main__':
    app.run(debug=True)