from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    # သင့် Database ထဲက အချက်အလက်များ
    users = [
        {"id": 1, "name": "Ko Shwe Tone", "cid": "SNTKT1239", "phone": "0123456789", "expiry": "2026-06-13", "price": 43000.0},
        {"id": 2, "name": "Daw Thin Thin Khing", "cid": "SNTKT2081", "phone": "0123456789", "expiry": "2026-06-14", "price": 43000.0},
        {"id": 3, "name": "Ko Yar Yar", "cid": "SNTKT2010", "phone": "0123456789", "expiry": "2026-05-05", "price": 43000.0}
    ]
    
    today = datetime.now()
    total_amount = 0
    
    for user in users:
        expiry_date = datetime.strptime(user['expiry'], "%Y-%m-%d")
        user['is_expired'] = expiry_date < today
        total_amount += user['price']
    
    return render_template('index.html', users=users, total_users=len(users), total_amount=total_amount)

if __name__ == '__main__':
    # ဖုန်းနဲ့ လပ်တော့ပ်ကနေ ဝင်ကြည့်လို့ရအောင် host='0.0.0.0' ထည့်ထားပါတယ်
    app.run(host='0.0.0.0', port=5000, debug=True)