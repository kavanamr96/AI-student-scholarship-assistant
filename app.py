
from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)


# Scholarship Assistant Knowledge Base

SCHOLARSHIPS = {
    "general": """
Scholarship options for BE/BTech students in India:

1. National Scholarship Portal (NSP) schemes.
2. Karnataka Post Matric Scholarship.
3. Karnataka Vidyasiri scheme, subject to current rules.
4. AICTE Pragati Scholarship for eligible girl students.
5. AICTE Saksham Scholarship for eligible students with disabilities.

Eligibility depends on the scheme, income, category,
academic performance and admission conditions.

Official websites:
NSP: https://scholarships.gov.in/
Karnataka SSP: https://ssp.postmatric.karnataka.gov.in/
AICTE: https://www.aicte-india.org/
""",

    "eligibility": """
Scholarship eligibility may depend on:

1. Family annual income.
2. Student category.
3. Previous examination marks.
4. Current course and year.
5. College and admission details.
6. Specific scheme conditions.

Please provide your course, year, category
and family annual income for more relevant guidance.
""",

    "documents": """
Common scholarship documents include:

1. Aadhaar card.
2. Income certificate.
3. Caste certificate, if applicable.
4. Previous year marks card.
5. Bank passbook.
6. College admission or bonafide certificate.
7. Passport-size photograph.
8. Student mobile number.

Exact documents depend on the scholarship scheme.
""",

    "application": """
General scholarship application process:

Step 1: Identify a suitable scholarship.
Step 2: Visit the official scholarship portal.
Step 3: Complete student registration.
Step 4: Log in to your account.
Step 5: Select the appropriate scholarship.
Step 6: Fill in personal and educational details.
Step 7: Upload the required documents.
Step 8: Check all information carefully.
Step 9: Submit the application.
Step 10: Save your application number.
Step 11: Track your application status.

NSP: https://scholarships.gov.in/
Karnataka SSP: https://ssp.postmatric.karnataka.gov.in/
""",

    "status": """
To check your scholarship application status:

1. Visit the official scholarship portal.
2. Log in using your registered credentials.
3. Open the application status section.
4. Select the academic year and scholarship.
5. View your application progress.

You may see statuses such as submitted,
pending verification, approved or rejected.

NSP: https://scholarships.gov.in/
Karnataka SSP: https://ssp.postmatric.karnataka.gov.in/

Never share your password or OTP.
""",

    "deadline": """
Scholarship application deadlines vary by scheme
and academic year.

Check the latest official notifications:

NSP: https://scholarships.gov.in/
Karnataka SSP: https://ssp.postmatric.karnataka.gov.in/
AICTE: https://www.aicte-india.org/

Do not rely on old application dates.
""",

    "amount": """
Scholarship amounts vary depending on the scheme,
student category, course, family income and eligibility.

Check the official scheme guidelines for the exact
amount applicable to your application.

NSP: https://scholarships.gov.in/
Karnataka SSP: https://ssp.postmatric.karnataka.gov.in/
""",

    "rejected": """
If your scholarship application is rejected:

1. Log in to the scholarship portal.
2. Read the rejection reason.
3. Check whether documents or details are incorrect.
4. Contact your college scholarship section.
5. Follow the portal's correction or appeal procedure,
   if available.

NSP: https://scholarships.gov.in/
Karnataka SSP: https://ssp.postmatric.karnataka.gov.in/
""",

    "nsp": """
National Scholarship Portal (NSP):

NSP is the Government of India's online scholarship portal.

Main features:
1. Student registration.
2. Scholarship scheme search.
3. Online application.
4. Document submission.
5. Application status tracking.

Website: https://scholarships.gov.in/
""",

    "ssp": """
Karnataka State Scholarship Portal (SSP):

SSP provides access to eligible Karnataka government
scholarship schemes.

Students can check available schemes, apply online
and track applications according to scheme rules.

Website: https://ssp.postmatric.karnataka.gov.in/
""",

    "vidyasiri": """
Karnataka Vidyasiri is a student welfare scheme.
Its benefits and eligibility depend on current
government guidelines.

Check:
https://ssp.postmatric.karnataka.gov.in/
""",

    "pragati": """
AICTE Pragati Scholarship:

This scheme supports eligible girl students
pursuing technical education.

Eligibility, admission conditions and benefits
depend on current AICTE guidelines.

Website: https://www.aicte-india.org/
""",

    "saksham": """
AICTE Saksham Scholarship:

This scheme supports eligible students with disabilities
pursuing technical education.

Check current eligibility and application guidelines at:
https://www.aicte-india.org/
"""
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    message = data.get("message", "").lower().strip()

    if not message:
        return jsonify({"reply": "Please enter your question."})

    clean = re.sub(r"[^a-z0-9\s]", " ", message)
    words = set(clean.split())

    # Greeting
    if words.intersection({"hi", "hello", "hey"}):
        reply = """
Hello! Welcome to Student Scholarship Assistant! 🎓

I can help you with:
1. Scholarships for BE students.
2. Eligibility criteria.
3. Required documents.
4. Application procedures.
5. NSP and Karnataka SSP.
6. Scholarship amounts and deadlines.
7. Application status and rejection.

Please ask your scholarship question!
"""

    # Application status
    elif any(x in clean for x in [
        "application status", "check status",
        "track status", "status of my application"
    ]):
        reply = SCHOLARSHIPS["status"]

    # Deadlines
    elif any(x in clean for x in [
        "last date", "deadline", "closing date",
        "when to apply", "application date"
    ]):
        reply = SCHOLARSHIPS["deadline"]

    # Amount
    elif any(x in clean for x in [
        "scholarship amount", "how much", "payment amount",
        "amount will i get"
    ]):
        reply = SCHOLARSHIPS["amount"]

    # Rejection
    elif any(x in clean for x in [
        "rejected", "rejection", "application failed"
    ]):
        reply = SCHOLARSHIPS["rejected"]

    # Documents
    elif any(x in clean for x in [
        "document", "documents", "certificate",
        "papers required", "what should i upload"
    ]):
        reply = SCHOLARSHIPS["documents"]

    # Eligibility
    elif any(x in clean for x in [
        "eligibility", "eligible", "qualification",
        "who can apply", "income limit"
    ]):
        reply = SCHOLARSHIPS["eligibility"]

    # Application process
    elif any(x in clean for x in [
        "how to apply", "apply for scholarship",
        "step by step", "application process",
        "how can i apply", "how to register"
    ]):
        reply = SCHOLARSHIPS["application"]

    # NSP
    elif "nsp" in words or "national scholarship portal" in clean:
        reply = SCHOLARSHIPS["nsp"]

    # Karnataka SSP
    elif "ssp" in words or "state scholarship portal" in clean:
        reply = SCHOLARSHIPS["ssp"]

    # Vidyasiri
    elif "vidyasiri" in words:
        reply = SCHOLARSHIPS["vidyasiri"]

    # Pragati
    elif "pragati" in words:
        reply = SCHOLARSHIPS["pragati"]

    # Saksham
    elif "saksham" in words:
        reply = SCHOLARSHIPS["saksham"]

    # BE / engineering scholarships
    elif (
        "be" in words or "btech" in words or
        "engineering" in words or
        "scholarship" in words
    ):
        reply = SCHOLARSHIPS["general"]

    # Unrelated or unknown questions
    else:
        reply = """
Sorry, I can answer only scholarship-related questions.

Try asking:
1. Which scholarships are available for BE students?
2. What are the eligibility criteria?
3. Which documents are required?
4. How can I apply step by step?
5. What is NSP?
6. How can I check my application status?
7. What is the last date?
8. How much scholarship amount can I get?
"""

    return jsonify({"reply": reply})


if __name__ == "__main__":
    print("Student Scholarship Assistant Started!")
    app.run(debug=False, use_reloader=False)
