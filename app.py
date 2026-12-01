# -*- coding: utf-8 -*-
import re
import json
import requests
from flask import Flask, request, jsonify, Response
import urllib3

# SSL ওয়ার্নিং বন্ধ করার জন্য
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

CREDIT_INFO = {
    "send_by": "KALYAN KING 💫",
    "telegram": "KGF CYBER TEAM 🌸",
    "script_type": "OPEN Source SCRIPT ....!",
    "private_link": "https://t.me/+d7CCU3-xSXg1ZWZl",
    "public_link": "https://t.me/KGF_TEAM_BD",
}

EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def _json_response(payload: dict, status: int = 200) -> Response:
    return Response(
        json.dumps(payload, ensure_ascii=False, indent=2),
        status=status,
        mimetype="application/json; charset=utf-8",
    )

def _extract_query() -> str:
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        return (
            (data.get("query") or "").strip()
            or (data.get("email") or "").strip()
            or (request.form.get("query") or "").strip()
            or (request.form.get("email") or "").strip()
        )
    return (
        (request.args.get("query") or "").strip()
        or (request.args.get("q") or "").strip()
        or (request.args.get("email") or "").strip()
    )

@app.route("/", methods=["GET", "POST"])
def search_email():
    searched_email = _extract_query()

    if not searched_email:
        return _json_response(
            {
                "status": "error",
                "message": "অনুগ্রহ করে একটি সঠিক ইমেইল বা কুয়েরি প্রদান করুন।",
                "credit": CREDIT_INFO,
            },
            status=400,
        )

    if not EMAIL_REGEX.match(searched_email):
        return _json_response(
            {
                "status": "error",
                "message": "অনুগ্রহ করে একটি সঠিক ইমেইল অ্যাড্রেস লিখুন।",
                "credit": CREDIT_INFO,
            },
            status=400,
        )

    payload = {
        "file": "/app/rpc/search.telefunc.ts",
        "name": "public_search",
        "args": [
            {
                "piis": [
                    {"type": "email", "value": searched_email, "pii_id": "1"}
                ],
                "main_breach_id": "!undefined",
            }
        ],
    }
    json_data = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36"
        ),
        "Content-Type": "text/plain",
        "Origin": "https://databreach.com",
        "Referer": "https://databreach.com/",
    }

    try:
        resp = requests.post(
            "https://databreach.com/_telefunc",
            data=json_data.encode("utf-8"),
            headers=headers,
            timeout=30,
            verify=False, 
        )
        response_text = resp.text
    except requests.RequestException as exc:
        return _json_response(
            {
                "status": "error",
                "message": f"নেটওয়ার্ক এরর: {exc}",
                "credit": CREDIT_INFO,
            },
            status=500,
        )

    try:
        decoded = json.loads(response_text)
    except json.JSONDecodeError:
        decoded = {}

    raw_data = decoded.get("return", decoded) if isinstance(decoded, dict) else decoded

    if isinstance(raw_data, dict):
        results_array = (
            raw_data.get("ret", {}).get("results")
            or raw_data.get("results")
            or []
        )
    elif isinstance(raw_data, list):
        results_array = raw_data
    else:
        results_array = []

    formatted_breaches = []
    if isinstance(results_array, list):
        for item in results_array:
            if not isinstance(item, dict):
                continue

            label = item.get("label") or item.get("breach_id") or "অজ্ঞাত ডাটাবেজ"
            attack_date = item.get("attack_date") or "তারিখ পাওয়া যায়নি"
            upload_date = item.get("upload_date") or "N/A"

            description_md = item.get("description_md") or ""
            description = re.sub(r"<[^>]+>", "", description_md) if description_md else "বিবরণ নেই"

            found_items = item.get("found") or []
            has_pass = False
            found_types = []
            if isinstance(found_items, list):
                for f in found_items:
                    if isinstance(f, dict) and f.get("type"):
                        found_types.append(f["type"])
                        if f["type"] == "pass":
                            has_pass = True

            formatted_breaches.append(
                {
                    "database_name": label,
                    "attack_date": attack_date,
                    "upload_date": upload_date,
                    "has_password": has_pass,
                    "exposed_types": found_types,
                    "description": description,
                }
            )

    total_found = len(formatted_breaches)
    is_safe = total_found == 0

    return _json_response(
        {
            "status": "success",
            "target_email": searched_email,
            "total_breaches": total_found,
            "is_safe": is_safe,
            "breaches": formatted_breaches,
            "credit": CREDIT_INFO,
        }
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
