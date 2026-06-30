import io
import os
import time
import requests
import pandas as pd
from bs4 import BeautifulSoup
from flask import Flask, render_template, jsonify, send_file

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES_DIR = os.path.join(BASE_DIR, 'templates')

app = Flask(__name__, template_folder=TEMPLATES_DIR)

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/125.0.0.0 Safari/537.36"
    )
}


def crawl_news():
    news_data = []
    for page in range(1, 10):
        url = f"https://finance.naver.com/news/mainnews.naver?&page={page}"
        res = requests.get(url, headers=HEADERS, timeout=10)
        res.encoding = "euc-kr"
        soup = BeautifulSoup(res.text, "html.parser")

        articles = soup.find_all(class_="articleSubject")
        for article in articles:
            title = article.get_text(strip=True)
            a_tag = article.find("a")
            href = a_tag["href"] if a_tag else ""
            if href and not href.startswith("http"):
                href = "https://finance.naver.com" + href
            if title:
                news_data.append({"page": page, "뉴스제목": title, "뉴스URL": href})

        time.sleep(0.3)

    return news_data


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/crawl")
def api_crawl():
    try:
        data = crawl_news()
        return jsonify({"success": True, "count": len(data), "data": data})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


@app.route("/api/download")
def api_download():
    try:
        data = crawl_news()
        df = pd.DataFrame(data, columns=["page", "뉴스제목", "뉴스URL"])
        buf = io.BytesIO()
        df.to_excel(buf, index=False)
        buf.seek(0)
        return send_file(
            buf,
            as_attachment=True,
            download_name="naver_finance_news.xlsx",
            mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
