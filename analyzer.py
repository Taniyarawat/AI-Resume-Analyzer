import pdfplumber

def extract_text(pdf_path):
    text="";
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text+=page.extract_text()
    return text

def analyze_skills(text):
    required_skills=["python","java","cpp","react","javascript","html","css","bootstrap","git","mysql","flask","dsa"]
    found_skills=[]
    missing_skills=[]
    for skill in required_skills:
            if skill.lower() in text.lower():
                found_skills.append(skill)
            else:
                missing_skills.append(skill) 
    ats_score=round((len(found_skills)/len(required_skills)) * 100,2)
    return found_skills, missing_skills, ats_score

def analyze_resume(text):
    text=text.lower()
    result={}
    result["Email"]="@" in text
    result["Phone"]=any(char.isdigit() for char in text)
    sections=[
         "Projects",
         "Education",
         "Skills",
         "Experience"
         ]
    for section in sections:
         result[section]=section.lower() in text
    return result

def calculate_strength(ats_score):
     if (ats_score<=60):
          return "Weak"
     elif (ats_score<=80):
         return "Average"
     else:
         return "Strong"