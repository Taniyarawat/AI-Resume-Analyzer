from flask import Flask, render_template, request
from analyzer import extract_text, analyze_skills, analyze_resume, calculate_strength
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
# app.config["UPLOAD_FOLDER"] = "uploads" professional method 

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload",methods=["POST"])
def upload():
    resume = request.files["resume"]
    filepath = os.path.join(UPLOAD_FOLDER, resume.filename)
    resume.save(filepath)
    text=extract_text(filepath)
    found_,missing_,ats_=analyze_skills(text)
    strength_=calculate_strength(ats_)
    result_=analyze_resume(text)
    return render_template("result.html", found=found_, missing = missing_, ats=ats_, result=result_, strength=strength_)

if __name__ == "__main__":
    app.run(debug=True)