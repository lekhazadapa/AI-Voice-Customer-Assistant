# extract.py

import openai
import os
import requests
import uuid
from datetime import datetime

openai.api_key = os.getenv("OPENAI_API_KEY")

def extract_fields_from_transcript(transcript):
    prompt = f"""
    Extract the following from this transcript:
    - Order Number
    - Main Issue (like return, tracking, cancellation, etc.)
    - Detailed Issue (briefly summarize)

    Respond in JSON format with keys: order_number, main_issue, detailed_issue.

    Transcript:
    {transcript}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4", 
        messages=[{"role": "user", "content": prompt}]
    )

    return eval(response.choices[0].message["content"])  # Convert string to dict


def send_to_make(data):
    webhook_url = "https://hook.eu2.make.com/y7jlkohyk81klt3odla6oxn4fxkxrw5b"  # Replace this
    response = requests.post(webhook_url, json=data)
    if response.status_code == 200:
        print("Sent to Make.com successfully")
    else:
        print(f"Error sending to Make.com: {response.status_code}, {response.text}")


def prepare_and_send(transcript):
    parsed = extract_fields_from_transcript(transcript)
    ticket_id = str(uuid.uuid4())[:8].upper()

    payload = {
        "DateTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Order Number": parsed["order_number"],
        "Main Issue": parsed["main_issue"],
        "Detailed Issue": parsed["detailed_issue"],
        "Ticket Number": ticket_id,
    }

    send_to_make(payload)
