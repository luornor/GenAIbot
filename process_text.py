#!/usr/bin/env python3

import cgi
import cgitb
import boto3
import json
import html

cgitb.enable()

print("Content-Type: text/html")
print()

form = cgi.FieldStorage()
user_input = form.getvalue("user_input")

print("""
<!DOCTYPE html>
<html>
<head>
  <title>AI Text Assistant Result</title>
  <style>
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      background: linear-gradient(135deg, #111827, #1f2937);
      color: #f9fafb;
      min-height: 100vh;
      padding: 40px 20px;
      box-sizing: border-box;
    }

    .container {
      max-width: 900px;
      margin: auto;
      background: #ffffff;
      color: #111827;
      padding: 35px;
      border-radius: 18px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.35);
    }

    h1 {
      margin-top: 0;
      color: #111827;
    }

    .response {
      background: #f3f4f6;
      padding: 20px;
      border-radius: 12px;
      line-height: 1.7;
      white-space: pre-wrap;
      margin-bottom: 25px;
    }

    textarea {
      width: 100%;
      height: 160px;
      padding: 15px;
      font-size: 16px;
      border: 1px solid #d1d5db;
      border-radius: 12px;
      resize: vertical;
      box-sizing: border-box;
    }

    button, .back-link {
      display: inline-block;
      margin-top: 15px;
      padding: 13px 20px;
      background: #2563eb;
      color: white;
      border: none;
      border-radius: 12px;
      font-size: 15px;
      font-weight: bold;
      cursor: pointer;
      text-decoration: none;
    }

    button:hover, .back-link:hover {
      background: #1d4ed8;
    }

    .error {
      background: #fee2e2;
      color: #991b1b;
      padding: 15px;
      border-radius: 12px;
    }
  </style>
</head>
<body>
<div class="container">
""")

if user_input:
    try:
        bedrock_client = boto3.client("bedrock-runtime", region_name="us-west-2")

        request_payload = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 500,
            "temperature": 0.7,
            "top_k": 250,
            "messages": [
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        }

        response = bedrock_client.invoke_model(
            modelId="global.anthropic.claude-sonnet-4-5-20250929-v1:0",
            body=json.dumps(request_payload)
        )

        result = json.loads(response["body"].read())
        processed_text = "".join([output["text"] for output in result["content"]])

        print("<h1>Processed Text</h1>")
        print(f'<div class="response">{html.escape(processed_text)}</div>')

    except Exception as e:
        print("<h1>Error</h1>")
        print(f'<div class="error">{html.escape(str(e))}</div>')

    print("""
    <form action="/cgi-bin/process_text.py" method="post">
      <textarea name="user_input" placeholder="Ask another question..."></textarea>
      <button type="submit">Generate Another Response</button>
    </form>
    <br>
    <a class="back-link" href="/">Back Home</a>
    """)
else:
    print("<h1>No input provided</h1>")
    print('<a class="back-link" href="/">Go Back</a>')

print("""
</div>
</body>
</html>
""")