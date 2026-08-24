{\rtf1\ansi\ansicpg1252\cocoartf2761
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 from flask import Flask, render_template, request, jsonify\
import re\
import requests\
from bs4 import BeautifulSoup\
\
app = Flask(__name__)\
\
@app.route("/", methods=["GET", "POST"])\
def index():\
    if request.method == "POST":\
        target_name = request.form.get("name", "").strip()\
        target_location = request.form.get("location", "").strip()\
        \
        # Run search query logic\
        query = f"\{target_name\} \{target_location\} phone contact"\
        search_url = f"https://html.duckduckgo.com/html/?q=\{requests.utils.quote(query)\}"\
        headers = \{\
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"\
        \}\
\
        scraped_text_pool = ""\
        try:\
            response = requests.get(search_url, headers=headers, timeout=10)\
            if response.status_code == 200:\
                soup = BeautifulSoup(response.text, 'html.parser')\
                results = soup.find_all('a', class_='result__snippet')\
                snippets_text = [snippet.get_text() for snippet in results]\
                scraped_text_pool = " ".join(snippets_text)\
            else:\
                scraped_text_pool = f"Search engine error status: \{response.status_code\}"\
        except Exception as e:\
            scraped_text_pool = f"Connection error: \{str(e)\}"\
\
        # Regex phone number filtering\
        phone_pattern = r"(?:\\+?212|0|\\+1)[\\s\\-\\.]?\\(?[1-9]\\)?[\\s\\-\\.]?\\d\{1,4\}[\\s\\-\\.]?\\d\{2,4\}[\\s\\-\\.]?\\d\{2,4\}"\
        raw_matches = re.findall(phone_pattern, scraped_text_pool)\
        \
        valid_phones = []\
        for match in raw_matches:\
            cleaned = match.strip()\
            if 8 <= sum(c.isdigit() for c in cleaned) <= 14:\
                valid_phones.append(cleaned)\
\
        dossier = \{\
            "name": target_name,\
            "location": target_location,\
            "phones": list(set(valid_phones)),\
            "corpus": scraped_text_pool[:300] + "..." if len(scraped_text_pool) > 300 else scraped_text_pool\
        \}\
        \
        return render_template("index.html", result=dossier)\
        \
    return render_template("index.html", result=None)\
\
if __name__ == "__main__":\
    app.run(debug=True)}