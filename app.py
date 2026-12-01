# -*- coding: utf-8 -*-
import re
import json
import requests
from flask import Flask, request, jsonify, Response
import urllib3

# SSL ওয়ার্নিং বন্ধ করার জন্য
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

# --- আপনার ক্রেডিট ---
CREDIT_INFO = {
    "name": "MUBIN BRO🎭",
    "telegram": "https://t.me/hello_join_our_chennel"
}

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# --- HTML ফ্রন্টএন্ড ডিজাইন ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="bn">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Data Breach Checker - MUBIN BRO🎭</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #0f172a; color: #f8fafc; display: flex; justify-content: center; padding: 20px; margin: 0; }
        .container { width: 100%; max-width: 600px; }
        .header { text-align: center; margin-bottom: 30px; }
        .header h1 { color: #38bdf8; margin-bottom: 5px; }
        .header p { color: #94a3b8; font-size: 14px; }
        .search-box { display: flex; gap: 10px; margin-bottom: 20px; }
        input[type="text"] { flex: 1; padding: 15px; border-radius: 8px; border: 1px solid #334155; background-color: #1e293b; color: white; font-size: 16px; outline: none; }
        input[type="text"]:focus { border-color: #38bdf8; }
        button { padding: 15px 25px; background-color: #38bdf8; color: #0f172a; border: none; border-radius: 8px; font-size: 16px; font-weight: bold; cursor: pointer; transition: 0.3s; }
        button:hover { background-color: #0ea5e9; }
        .result-box { background-color: #1e293b; padding: 20px; border-radius: 10px; border: 1px solid #334155; display: none; }
        .safe { border-left: 5px solid #22c55e; }
        .danger { border-left: 5px solid #ef4444; }
        .breach-item { background-color: #0f172a; padding: 15px; border-radius: 8px; margin-top: 15px; border: 1px solid #334155; }
        .breach-title { color: #f87171; font-weight: bold; font-size: 18px; margin-bottom: 5px; }
        .breach-detail { font-size: 14px; color: #cbd5e1; margin-bottom: 5px; }
        .tag { display: inline-block; padding: 3px 8px; border-radius: 4px; font-size: 12px; font-weight: bold; margin-right: 5px; background-color: #ef4444; color: white; }
        .credit-footer { text-align: center; margin-top: 30px; font-size: 14px; color: #64748b; border-top: 1px solid #334155; padding-top: 15px; }
        .credit-footer a { color: #38bdf8; text-decoration: none; font-weight: bold; }
        .loading { text-align: center; display: none; margin: 20px 0; color: #38bdf8; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🛡️ Data Breach Checker</h1>
            <p>আপনার ইমেইলটি কোথায় লিক হয়েছে তা জানুন</p>
        </div>
        
        <div class="search-box">
            <input type="text" id="emailInput" placeholder="আপনার ইমেইল দিন (e.g. test@gmail.com)">
            <button onclick="checkEmail()">চেক করুন</button>
        </div>
        
        <div id="loading" class="loading">
            <h3>🔄 ডাটা খোঁজা হচ্ছে... একটু অপেক্ষা করুন...</h3>
        </div>

        <div id="result" class="result-box">
            <!-- রেজাল্ট এখানে দেখাবে -->
        </div>

        <div class="credit-footer">
            <p>Powered By: <strong style="color:#f8fafc;">{name}</strong></p>
            <p><a href="{telegram}" target="_blank">Join Our Telegram Channel</a></p>
        </div>
    </div>

    <script>
        async function checkEmail() {
            const email = document.getElementById('emailInput').value.trim();
            const resultBox = document.getElementById('result');
            const loading = document.getElementById('loading');
            
            if (!email || !email.includes('@')) {
                alert('অনুগ্রহ করে সঠিক ইমেইল দিন!');
                return;
            }

            resultBox.style.display = 'none';
            loading.style.display = 'block';

            try {
                const response = await fetch('/api/check?query=' + encodeURIComponent(email));
                const data = await response.json();
                
                loading.style.display = 'none';
                resultBox.style.display = 'block';

                if (data.status === 'error') {
                    resultBox.className = 'result-box danger';
                    resultBox.innerHTML = `<h3 style="color:#ef4444;">❌ ${data.message}</h3>`;
                    return;
                }

                if (data.is_safe) {
                    resultBox.className = 'result-box safe';
                    resultBox.innerHTML = `
                        <h3 style="color:#22c55e;">✅ আপনার ইমেইলটি নিরাপদ!</h3>
                        <p class="breach-detail">আমাদের ডাটাবেজে <b>${data.target_email}</b> কোনো লিক হওয়া ডাটায় পাওয়া যায়নি।</p>
                    `;
                } else {
                    resultBox.className = 'result-box danger';
                    let breachHtml = `
                        <h3 style="color:#ef4444;">🚨 সতর্কতা! আপনার ইমেইল ${data.total_breaches} টি ব্রিচে পাওয়া গেছে!</h3>
                        <p class="breach-detail">ইমেইল: <b>${data.target_email}</b></p>
                    `;
                    
                    data.breaches.forEach(b => {
                        let passStatus = b.has_password ? `<span class="tag">Password Leaked</span>` : '';
                        let types = b.exposed_types.map(t => `<span class="tag" style="background:#64748b;">${t}</span>`).join('');
                        
                        breachHtml += `
                            <div class="breach-item">
                                <div class="breach-title">${b.database_name}</div>
                                <p class="breach-detail">📅 Date: ${b.attack_date}</p>
                                <p class="breach-detail">${passStatus} ${types}</p>
                            </div>
                        `;
                    });
                    resultBox.innerHTML = breachHtml;
                }
            } catch (error) {
                loading.style.display = 'none';
                resultBox.style.display = 'block';
                resultBox.className = 'result-box danger';
                resultBox.innerHTML = `<h3 style="color:#ef4444;">নেটওয়ার্ক সমস্যা হয়েছে। আবার চেষ্টা করুন।</h3>`;
            }
        }
    </script>
</body>
</html>
"""

def _extract_query() -> str:
    return (
        (request.args.get("query") or "").strip()
        or (request.args.get("q") or "").strip()
        or (request.args.get("email") or "").strip()
    )

# --- মেইন পেজ (HTML) ---
@app.route("/", methods=["GET"])
def home():
    if _extract_query():
        # যদি সরাসরি URL এ ?query= থাকে, তবে JSON রেসপন্স দিবে
        return search_email()
    
    # না থাকলে সুন্দর HTML পেজ দেখাবে
    html_content = HTML_TEMPLATE.replace("{name}", CREDIT_INFO["name"]) \
                                .replace("{telegram}", CREDIT_INFO["telegram"])
    return Response(html_content, mimetype="text/html")

# --- API এন্ডপয়েন্ট (JSON) ---
@app.route("/api/check", methods=["GET", "POST"])
def search_email():
    searched_email = _extract_query()
    
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        searched_email = (data.get("query") or data.get("email") or searched_email).strip()

    if not searched_email or not EMAIL_REGEX.match(searched_email):
        return jsonify({"status": "error", "message": "সঠিক ইমেইল দিন।", "credit": CREDIT_INFO}), 400

    payload = {
        "file": "/app/rpc/search.telefunc.ts",
        "name": "public_search",
        "args": [{"piis": [{"type": "email", "value": searched_email, "pii_id": "1"}], "main_breach_id": "!undefined"}]
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
        "Content-Type": "text/plain",
        "Origin": "https://databreach.com",
        "Referer": "https://databreach.com/",
    }

    try:
        resp = requests.post("https://databreach.com/_telefunc", data=json.dumps(payload).encode("utf-8"), headers=headers, timeout=30, verify=False)
        decoded = resp.json()
    except Exception as e:
        return jsonify({"status": "error", "message": f"নেটওয়ার্ক এরর: {str(e)}", "credit": CREDIT_INFO}), 500

    raw_data = decoded.get("return", decoded) if isinstance(decoded, dict) else decoded
    results_array = raw_data.get("ret", {}).get("results", []) if isinstance(raw_data, dict) else []

    formatted_breaches = []
    for item in results_array:
        if not isinstance(item, dict): continue
        formatted_breaches.append({
            "database_name": item.get("label") or item.get("breach_id") or "অজ্ঞাত ডাটাবেজ",
            "attack_date": item.get("attack_date") or "N/A",
            "has_password": any(f.get("type") == "pass" for f in item.get("found", []) if isinstance(f, dict)),
            "exposed_types": [f.get("type") for f in item.get("found", []) if isinstance(f, dict) and f.get("type")],
        })

    return jsonify({
        "status": "success",
        "target_email": searched_email,
        "total_breaches": len(formatted_breaches),
        "is_safe": len(formatted_breaches) == 0,
        "breaches": formatted_breaches,
        "credit": CREDIT_INFO
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
