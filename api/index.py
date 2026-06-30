import os
from flask import Flask, render_template, request, jsonify

# Vercel serverless 환경: templates 폴더를 프로젝트 루트 기준 절대경로로 지정
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES_DIR = os.path.join(BASE_DIR, 'templates')

app = Flask(__name__, template_folder=TEMPLATES_DIR)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json(silent=True) or {}
    try:
        height = float(data['height'])
        weight = float(data['weight'])
    except (KeyError, ValueError, TypeError):
        return jsonify({'error': '올바른 값을 입력해 주세요.'}), 400

    if not (50 <= height <= 250):
        return jsonify({'error': '키는 50~250cm 범위로 입력해 주세요.'}), 400
    if not (1 <= weight <= 300):
        return jsonify({'error': '몸무게는 1~300kg 범위로 입력해 주세요.'}), 400

    bmi = weight / ((height / 100) ** 2)

    if bmi < 18.5:
        category, cat_id = '저체중', 'under'
    elif bmi < 25:
        category, cat_id = '정상', 'normal'
    elif bmi < 30:
        category, cat_id = '과체중', 'over'
    else:
        category, cat_id = '비만', 'obese'

    return jsonify({
        'bmi': round(bmi, 1),
        'category': category,
        'cat_id': cat_id,
    })


# 로컬 실행용 (Vercel에서는 무시됨)
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
