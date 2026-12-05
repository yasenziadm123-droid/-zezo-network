from flask import Flask, render_template_string
import subprocess
import json

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ZEZO NETWORK</title>
<style>
body{background:#101827;color:white;font-family:Arial;text-align:center;padding:20px}
h1{color:#39d5ff}
.card{background:#1d2a3c;padding:20px;margin:15px;border-radius:15px}
.value{font-size:30px;color:#39d5ff;font-weight:bold}
</style>
</head>
<body>
<h1>ZEZO NETWORK</h1>
<p>مراقبة شبكة Vodafone</p>
<div class="card">قوة الإشارة dBm<div class="value">{{dbm}}</div></div>
<div class="card">جودة الإشارة RSRQ<div class="value">{{rsrq}}</div></div>
<div class="card">تردد الشبكة Band<div class="value">{{band}}</div></div>
<div class="card">نوع الشبكة<div class="value">{{network}}</div></div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML,
        dbm="غير متاح على الاستضافة",
        rsrq="غير متاح على الاستضافة",
        band="غير متاح على الاستضافة",
        network="غير متاح على الاستضافة"
    )

@app.route("/health")
def health():
    return {"status": "online", "project": "ZEZO NETWORK"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
