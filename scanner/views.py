from django.shortcuts import render, redirect
from PyPDF2 import PdfReader
from .models import Resume, Student
from .skills import SKILLS
import re
from reportlab.pdfgen import canvas
from django.http import HttpResponse
from reportlab.lib.colors import HexColor
from datetime import datetime
from .skills import SKILLS
from .ai_suggestions import AI_SKILL_SUGGESTIONS
from .nlp_engine import calculate_similarity


def home(request):
    return render(request, "home.html")


def student_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        student = Student.objects.filter(
            username=username,
            password=password
        ).first()

        if student:
            return redirect("student_dashboard")

        return render(
            request,
            "student_login.html",
            {
                "error": "Account not found. Please Sign Up"
            }
        )

    return render(request, "student_login.html")


def student_signup(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        if Student.objects.filter(username=username).exists():

            return render(
                request,
                "student_signup.html",
                {
                    "error": "Username already exists"
                }
            )

        Student.objects.create(
            username=username,
            password=password
        )

        return redirect("student_login")

    return render(request, "student_signup.html")


def student_dashboard(request):
    
    score = None
    matched_skills = []
    missing_skills = []

    if request.method == "POST":

        name = request.POST.get("name")
        resume = request.FILES.get("resume")
        job_description = request.POST.get("job_description", "")

        if resume:

            reader = PdfReader(resume)

            text = ""

            for page in reader.pages:

                extracted = page.extract_text()

                if extracted:
                    text += extracted

            # -----------------------------
            # ATS Skill Matching
            # -----------------------------

            resume_text = text.lower()
            jd_text = job_description.lower()

            matched_skills = []
            missing_skills = []

            for skill in SKILLS:

                if re.search(r"\b" + re.escape(skill) + r"\b", jd_text):

                    if re.search(r"\b" + re.escape(skill) + r"\b", resume_text):

                        matched_skills.append(skill)

                    else:

                        missing_skills.append(skill)

            total_skills = len(matched_skills) + len(missing_skills)

            # -----------------------------
            # Keyword ATS Score
            # -----------------------------

            if total_skills > 0:

                keyword_score = int(
                    (len(matched_skills) / total_skills) * 100
                )

            else:

                keyword_score = 0

            # -----------------------------
            # NLP Similarity Score
            # -----------------------------

            nlp_score = calculate_similarity(
                text,
                job_description
            )

            # -----------------------------
            # Final ATS Score
            # -----------------------------

            score = int(
                (keyword_score + nlp_score) / 2
            )

            Resume.objects.create(

                name=name,
                resume=resume,
                resume_text=text,
                ats_score=score

            )

            # -----------------------------
            # Store Session Data
            # -----------------------------

            request.session["keyword_score"] = keyword_score
            request.session["nlp_score"] = nlp_score
            request.session["score"] = score
            request.session["matched_skills"] = matched_skills
            request.session["missing_skills"] = missing_skills

            return render(request, "scanning.html")

    return render(request, "student_dashboard.html")
def ats_result(request):
    
    score = request.session.get("score", 0)
    matched_skills = request.session.get("matched_skills", [])
    missing_skills = request.session.get("missing_skills", [])

    # =====================================
    # Smart AI Suggestions
    # =====================================

    suggestions = []

    for skill in missing_skills:

        key = skill.lower()

        if key in AI_SKILL_SUGGESTIONS:

            suggestions.append(
                AI_SKILL_SUGGESTIONS[key]
            )

        else:

            suggestions.append(
                f"Improve your knowledge of {skill} to increase your ATS score."
            )

    # If no missing skills
    if not suggestions:

        suggestions.append(
            "Excellent! Your resume matches the Job Description very well."
        )

        suggestions.append(
            "Your resume is highly ATS compatible."
        )

        suggestions.append(
            "Keep your projects and certifications updated."
        )

    # Save suggestions for PDF report
    request.session["suggestions"] = suggestions

    return render(

        request,

        "ats_result.html",

        {

            "ats_score": score,
            "score": score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "suggestions": suggestions,

        },

    )

    return render(

        request,

        "ats_result.html",

        {

            "ats_score": score,
            "score": score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "suggestions": suggestions,

        },

    )

def download_report(request):

    score = request.session.get("score", 0)
    matched_skills = request.session.get("matched_skills", [])
    missing_skills = request.session.get("missing_skills", [])
    suggestions = request.session.get("suggestions", [])

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="ATS_Report.pdf"'

    pdf = canvas.Canvas(response)
    width = 595
    height = 842

    # ===================================
    # Header
    # ===================================

    pdf.setTitle("ATS Resume Report")

    pdf.setFillColor(HexColor("#0F172A"))
    pdf.rect(0, 790, width, 52, fill=1)

    pdf.setFillColor(HexColor("#FFFFFF"))
    pdf.setFont("Helvetica-Bold", 22)
    pdf.drawCentredString(width / 2, 810, "ATS RESUME SCANNER REPORT")

    # ===================================
    # Candidate Information
    # ===================================

    y = 760

    pdf.setFillColor(HexColor("#000000"))
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(40, y, "Candidate Information")

    y -= 25

    pdf.setFont("Helvetica", 12)

    pdf.drawString(50, y, "Candidate Name : Demo Student")

    y -= 20

    pdf.drawString(
        50,
        y,
        "Generated On : " + datetime.now().strftime("%d %B %Y %I:%M %p")
    )

    y -= 20

    pdf.drawString(50, y, f"ATS Score : {score}%")

    # ===================================
    # Score Status
    # ===================================

    y -= 45

    if score >= 80:
        color = HexColor("#16A34A")
        status = "Excellent Resume"

    elif score >= 60:
        color = HexColor("#F59E0B")
        status = "Good Resume"

    else:
        color = HexColor("#DC2626")
        status = "Needs Improvement"

    pdf.setFillColor(color)
    pdf.roundRect(40, y - 10, 200, 35, 8, fill=1)

    pdf.setFillColor(HexColor("#FFFFFF"))
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawCentredString(140, y + 2, status)

    # ===================================
    # Matched Skills
    # ===================================

    y -= 55

    pdf.setFillColor(HexColor("#059669"))
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(40, y, "MATCHED SKILLS")

    pdf.setFillColor(HexColor("#000000"))
    pdf.setFont("Helvetica", 12)

    y -= 20

    if matched_skills:

        for skill in matched_skills:
            pdf.drawString(60, y, "• " + skill)
            y -= 18

    else:
        pdf.drawString(60, y, "No matched skills.")
        y -= 18

    # ===================================
    # Missing Skills
    # ===================================

    y -= 15

    pdf.setFillColor(HexColor("#DC2626"))
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(40, y, "MISSING SKILLS")

    pdf.setFillColor(HexColor("#000000"))
    pdf.setFont("Helvetica", 12)

    y -= 20

    if missing_skills:

        for skill in missing_skills:
            pdf.drawString(60, y, "• " + skill)
            y -= 18

    else:
        pdf.drawString(60, y, "No missing skills.")
        y -= 18

    # ===================================
    # AI Suggestions
    # ===================================

    y -= 20

    pdf.setFillColor(HexColor("#2563EB"))
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(40, y, "AI SUGGESTIONS")

    pdf.setFillColor(HexColor("#000000"))
    pdf.setFont("Helvetica", 12)

    y -= 20

    if suggestions:

        for item in suggestions:
            pdf.drawString(60, y, "• " + item)
            y -= 18

    else:

        pdf.drawString(60, y, "No suggestions available.")
        y -= 18

    # ===================================
    # Resume Summary
    # ===================================

    y -= 20

    pdf.setFillColor(HexColor("#111827"))
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(40, y, "RESUME SUMMARY")

    y -= 22

    pdf.setFont("Helvetica", 11)

    summary = (
        "Your resume has been analyzed using our AI-powered ATS Resume Scanner. "
        "The score is calculated using keyword matching, technical skills, "
        "job description relevance, and ATS compatibility."
    )

    pdf.drawString(50, y, summary[:80])

    y -= 18

    pdf.drawString(50, y, summary[80:])

    # ===================================
    # Footer
    # ===================================

    pdf.setStrokeColor(HexColor("#CBD5E1"))
    pdf.line(40, 60, 555, 60)

    pdf.setFillColor(HexColor("#64748B"))
    pdf.setFont("Helvetica", 10)

    pdf.drawCentredString(
        width / 2,
        40,
        "Generated by ATS Resume Scanner | AI Powered Resume Analysis"
    )

    pdf.save()

    return response
def scan_history(request):
    
    resumes = Resume.objects.all().order_by("-created_at")

    return render(
        request,
        "scan_history.html",
        {
            "resumes": resumes
        }
    )