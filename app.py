import os
import json
import boto3
import requests
from flask import Flask, render_template, request
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

s3 = boto3.client(
    "s3",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_DEFAULT_REGION"),
)
BUCKET = os.getenv("S3_BUCKET")


def get_weather(city):
    # wttr.in は API キー不要
    r = requests.get(f"https://wttr.in/{city}?format=j1", timeout=10)
    return r.json()


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    if request.method == "POST":
        city = request.form["city"]
        weather = get_weather(city)
        s3.put_object(Bucket=BUCKET, Key=f"{city}.json", Body=json.dumps(weather))
    return render_template("index.html", weather=weather)


if __name__ == "__main__":
    app.run(debug=True)
