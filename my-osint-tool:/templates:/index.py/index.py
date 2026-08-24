{\rtf1\ansi\ansicpg1252\cocoartf2761
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 <!DOCTYPE html>\
<html lang="en">\
<head>\
    <meta charset="UTF-8">\
    <title>OSINT Target Lookup</title>\
    <style>\
        body \{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #0f172a; color: #f8fafc; padding: 40px; display: flex; justify-content: center; \}\
        .container \{ width: 100%; max-width: 600px; background: #1e293b; padding: 30px; border-radius: 12px; box-shadow: 0 10px 25px rgba(0,0,0,0.3); \}\
        h2 \{ margin-top: 0; color: #38bdf8; \}\
        label \{ display: block; margin-top: 15px; font-size: 14px; color: #94a3b8; \}\
        input[type="text"] \{ width: 100%; padding: 12px; margin-top: 5px; background: #0f172a; border: 1px solid #334155; color: #fff; border-radius: 6px; box-sizing: border-box; \}\
        button \{ margin-top: 20px; width: 100%; background: #0284c7; color: white; border: none; padding: 12px; font-size: 16px; font-weight: bold; border-radius: 6px; cursor: pointer; transition: background 0.2s; \}\
        button:hover \{ background: #0369a1; \}\
        .result-box \{ margin-top: 25px; background: #0f172a; padding: 20px; border-radius: 6px; border: 1px solid #334155; \}\
        .tag \{ background: #0369a1; color: #e0f2fe; padding: 4px 8px; border-radius: 4px; font-family: monospace; display: inline-block; margin-top: 5px; \}\
    </style>\
</head>\
<body>\
    <div class="container">\
        <h2>OSINT Lookup Tool</h2>\
        <form method="POST">\
            <label>Target Name:</label>\
            <input type="text" name="name" placeholder="e.g., Houssam Karmouchi" required>\
            \
            <label>Location / Address:</label>\
            <input type="text" name="location" placeholder="e.g., Mohammedia" required>\
            \
            <button type="submit">Run Investigation</button>\
        </form>\
\
        \{% if result %\}\
        <div class="result-box">\
            <h3>Dossier for \{\{ result.name \}\} (\{\{ result.location \}\})</h3>\
            <p><strong>Extracted Numbers:</strong></p>\
            \{% if result.phones %\}\
                \{% for phone in result.phones %\}\
                    <span class="tag">\{\{ phone \}\}</span><br>\
                \{% endfor %\}\
            \{% else %\}\
                <span style="color: #ef4444;">No verified public phone matches found.</span>\
            \{% endif %\}\
            <p style="margin-top: 15px; font-size: 12px; color: #64748b;"><strong>Snippet Preview:</strong> \{\{ result.corpus \}\}</p>\
        </div>\
        \{% endif %\}\
    </div>\
</body>\
</html>}