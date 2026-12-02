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

# --- প্রফেশনাল HTML ফ্রন্টএন্ড ডিজাইন ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="bn">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Data Breach Scanner | MUBIN BRO🎭</title>
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #0b0f19;
            --card-bg: rgba(255, 255, 255, 0.05);
            --border-color: rgba(255, 255, 255, 0.1);
            --primary: #00f2fe;
            --primary-hover: #4facfe;
            --danger: #ff4b4b;
            --success: #00e676;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Poppins', sans-serif;
        }

        body {
            background-color: var(--bg-color);
            background-image: 
                radial-gradient(at 0% 0%, rgba(0, 242, 254, 0.15) 0px, transparent 50%),
                radial-gradient(at 100% 100%, rgba(79, 172, 254, 0.15) 0px, transparent 50%);
            color: #ffffff;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            width: 100%;
            max-width: 650px;
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid var(--border-color);
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
            animation: fadeIn 0.5s ease-out;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .header {
            text-align: center;
            margin-bottom: 30px;
        }

        .header h1 {
            font-size: 28px;
            background: linear-gradient(to right, var(--primary), var(--primary-hover));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
        }

        .header p {
            color: #a0aec0;
            font-size: 14px;
        }

        .search-box {
            display: flex;
            gap: 15px;
            margin-bottom: 25px;
            position: relative;
        }

        input[type="text"] {
            flex: 1;
            padding: 16px 20px;
            border-radius: 12px;
            border: 1px solid var(--border-color);
            background: rgba(0, 0, 0, 0.2);
            color: white;
            font-size: 16px;
            outline: none;
            transition: all 0.3s ease;
        }

        input[type="text"]:focus {
            border-color: var(--primary);
            box-shadow: 0 0 10px rgba(0, 242, 254, 0.2);
        }

        button {
            padding: 16px 30px;
            background: linear-gradient(to right, var(--primary), var(--primary-hover));
            color: #000;
            border: none;
            border-radius: 12px;
            font-size: 16px;
            font-weight: 700;
            cursor: pointer;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0, 242, 254, 0.4);
        }

        .result-box {
            background: rgba(0, 0, 0, 0.3);
            border-radius: 12px;
            padding: 25px;
            display: none;
            border: 1px solid var(--border-color);
            animation: slideUp 0.4s ease-out;
        }

        @keyframes slideUp {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .result-box.safe {
            border-left: 4px solid var(--success);
            box-shadow: 0 0 15px rgba(0, 230, 118, 0.1);
        }

        .result-box.danger {
            border-left: 4px solid var(--danger);
            box-shadow: 0 0 15px rgba(255, 75, 75, 0.1);
        }

        .breach-item {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid var(--border-color);
            border-radius: 10px;
            padding: 15px;
            margin-top: 15px;
            transition: all 0.3s ease;
        }

        .breach-item:hover {
            border-color: var(--danger);
            transform: translateX(5px);
        }

        .breach-title {
            color: var(--danger);
            font-weight: 600;
            font-size: 18px;
            margin-bottom: 8px;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .breach-detail {
            font-size: 13px;
            color: #a0aec0;
            margin-bottom: 5px;
        }

        .tag {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 6px;
            font-size: 11px;
            font-weight: 600;
            margin-right: 5px;
            margin-top: 5px;
        }

        .tag-danger { background: rgba(255, 75, 75, 0.2); color: var(--danger); border: 1px solid rgba(255, 75, 75, 0.3); }
        .tag-info { background: rgba(160, 174, 192, 0.2); color: #cbd5e1; border: 1px solid rgba(160, 174, 192, 0.3); }

        .credit-footer {
            text-align: center;
            margin-top: 35px;
            padding-top: 20px;
            border-top: 1px solid var(--border-color);
            font-size: 13px;
            color: #a0aec0;
        }

        .credit-footer a {
            color: var(--primary);
            text-decoration: none;
            font-weight: 600;
            transition: color 0.3s;
        }

        .credit-footer a:hover {
            color: var(--primary-hover);
        }

        .loading {
            text-align: center;
            display: none;
            margin: 30px 0;
        }

        .spinner {
            width: 40px;
            height: 40px;
            border: 4px solid rgba(255, 255, 255, 0.1);
            border-left-color: var(--primary);
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 15px auto;
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🛡️ Data Breach Scanner</h1>
            <p>আপনার ব্যক্তিগত তথ্য সুরক্ষিত রাখুন</p>
        </div>
        
        <div class="search-box">
            <input type="text" id="emailInput" placeholder="আপনার ইমেইল দিন (e.g. test@gmail.com)">
            <button onclick="checkEmail()">Scan Now</button>
        </div>
        
        <div id="loading" class="loading">
            <div class="spinner"></div>
            <p style="color: var(--primary); font-size: 14px;">Scanning Dark Web Databases...</p>
        </div>

        <div id="result" class="result-box">
            <!-- রেজাল্ট এখানে দেখাবে -->
        </div>

        <div class="credit-footer">
            <p>Developed by <strong style="color:#fff;">{name}</strong></p>
            <p style="margin-top: 5px;"><a href="{telegram}" target="_blank">Join Our Telegram Community</a></p>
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
                    resultBox.innerHTML = `<h3 style="color:var(--danger);">❌ ${data.message}</h3>`;
                    return;
                }

                if (data.is_safe) {
                    resultBox.className = 'result-box safe';
                    resultBox.innerHTML = `
                        <h3 style="color:var(--success); margin-bottom: 10px;">✅ ইমেইলটি সম্পূর্ণ নিরাপদ!</h3>
                        <p class="breach-detail">আমাদের লেটেস্ট ডাটাবেজে <b>${data.target_email}</b> কোনো ধরনের লিক বা হ্যাকিং প্রমাণ পাওয়া যায়নি।</p>
                    `;
                } else {
                    resultBox.className = 'result-box danger';
                    let breachHtml = `
                        <h3 style="color:var(--danger); margin-bottom: 5px;">🚨 সতর্কতা!</h3>
                        <p class="breach-detail" style="margin-bottom: 15px;">ইমেইল <b>${data.target_email}</b> মোট <b>${data.total_breaches}</b> টি ডাটাবেজে লিক হয়েছে।</p>
                    `;
                    
                    data.breaches.forEach(b => {
                        let passStatus = b.has_password ? `<span class="tag tag-danger">Password Compromised</span>` : '';
                        let types = b.exposed_types.map(t => `<span class="tag tag-info">${t.toUpperCase()}</span>`).join('');
                        
                        breachHtml += `
                            <div class="breach-item">
                                <div class="breach-title">⚠️ ${b.database_name}</div>
                                <p class="breach-detail">📅 লিক হওয়ার তারিখ: ${b.attack_date}</p>
                                <div style="margin-top: 8px;">${passStatus} ${types}</div>
                            </div>
                        `;
                    });
                    resultBox.innerHTML = breachHtml;
                }
            } catch (error) {
                loading.style.display = 'none';
                resultBox.style.display = 'block';
                resultBox.className = 'result-box danger';
                resultBox.innerHTML = `<h3 style="color:var(--danger);">সার্ভার এরর! আবার চেষ্টা করুন।</h3>`;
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
        return search_email()
    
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
