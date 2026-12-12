from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)  # فعال‌سازی CORS برای ارتباط با فایل‌های HTML

# تابع ساخت دیتابیس و جدول کاربران
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nickname TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# مسیر ثبت‌نام
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    nickname = data.get('nickname')
    password = data.get('password')
    
    if not nickname or not password:
        return jsonify({'error': 'لطفاً تمام فیلدها را پر کنید.'}), 400
        
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (nickname, password) VALUES (?, ?)', (nickname, password))
        conn.commit()
        conn.close()
        return jsonify({'message': f'{nickname} عزیز، ثبت‌نام با موفقیت انجام شد!'}), 200
    except sqlite3.IntegrityError:
        return jsonify({'error': 'این اسم مستعار قبلاً ثبت شده است! لطفاً اسم دیگری انتخاب کنید.'}), 400

# مسیر ورود
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    nickname = data.get('nickname')
    password = data.get('password')
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE nickname = ? AND password = ?', (nickname, password))
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return jsonify({'message': f'خوش آمدید {nickname}!'}), 200
    else:
        return jsonify({'error': 'اسم مستعار یا رمز عبور اشتباه است.'}), 401

if __name__ == '__main__':
    init_db()
    print("سرور پایتون روی پورت 5000 در حال اجراست...")
    app.run(debug=True, port=5000)