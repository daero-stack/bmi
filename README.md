# BMI 계산기

키와 몸무게로 체질량지수(BMI)를 계산하는 Flask 웹 앱입니다.

## 로컬 실행

```bash
pip install -r requirements.txt
python api/index.py
# http://127.0.0.1:5000 접속
```

## Vercel 배포

이 저장소를 Vercel에 import 하면 자동으로 배포됩니다.
- `api/index.py` — Flask serverless 함수
- `vercel.json` — 라우팅 및 빌드 설정
- `templates/index.html` — 프론트엔드 UI

## .exe 빌드 (선택)

데스크톱 실행 파일이 필요하면:

```bash
pip install pyinstaller
pyinstaller bmi.spec --clean --noconfirm
# dist/BMI계산기.exe 생성
```
