from django.shortcuts import render, redirect, get_object_or_404
from .models import Resume
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
import random


# -------------------------
# AI SUMMARY GENERATOR
# -------------------------
def generate_summary(name, skills, role):

    templates = [

        f"{name} is a passionate {role} skilled in {skills}. Strong understanding of software development and problem-solving.",

        f"Enthusiastic {role} with knowledge in {skills}. Interested in building real-world applications.",

        f"{name} is a motivated {role} experienced in {skills}. Passionate about learning new technologies.",

        f"Dedicated {role} with expertise in {skills} and clean coding practices."

    ]

    return random.choice(templates)


# -------------------------
# HOME
# -------------------------
def home(request):

    return render(request, 'builder/home.html')


# -------------------------
# RESUME FORM
# -------------------------
@login_required(login_url='/login/')
def resume_form(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        address = request.POST.get('address', '')
        role = request.POST.get('role', '')
        education = request.POST.get('education', '')
        experience = request.POST.get('experience', '')
        skills = request.POST.get('skills', '')
        projects = request.POST.get('projects', '')
        certifications = request.POST.get('certifications', '')
        achievements = request.POST.get('achievements', '')

        # AI Summary
        summary = generate_summary(
            full_name,
            skills,
            role
        )

        # SAVE TO DATABASE
        Resume.objects.create(

            user=request.user,
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            role=role,
            education=education,
            experience=experience,
            skills=skills,
            projects=projects,
            certifications=certifications,
            achievements=achievements,
            summary=summary

        )

        return redirect('/dashboard/')

    return render(request, 'builder/resume_form.html')


# -------------------------
# DASHBOARD
# -------------------------
@login_required(login_url='/login/')
def dashboard(request):

    resumes = Resume.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'builder/dashboard.html',
        {'resumes': resumes}
    )


# -------------------------
# DELETE RESUME
# -------------------------
@login_required(login_url='/login/')
def delete_resume(request, id):

    resume = get_object_or_404(
        Resume,
        id=id,
        user=request.user
    )

    resume.delete()

    return redirect('/dashboard/')


# -------------------------
# PDF DOWNLOAD
# -------------------------
@login_required(login_url='/login/')
def download_pdf(request):

    resume_id = request.GET.get('id')

    resume = Resume.objects.get(
        id=resume_id,
        user=request.user
    )

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename="resume.pdf"'
    )

    p = canvas.Canvas(response)

    y = 800

    # TITLE
    p.setFont("Helvetica-Bold", 22)
    p.drawString(170, y, resume.full_name)

    y -= 30
    p.line(50, y, 550, y)

    # CONTACT INFO
    y -= 30
    p.setFont("Helvetica", 12)

    p.drawString(
        50,
        y,
        f"Email: {resume.email}"
    )

    y -= 20

    p.drawString(
        50,
        y,
        f"Phone: {resume.phone}"
    )

    y -= 20

    p.drawString(
        50,
        y,
        f"Address: {resume.address}"
    )

    # ROLE
    y -= 40

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "TARGET ROLE")

    y -= 20

    p.setFont("Helvetica", 11)
    p.drawString(50, y, resume.role[:80])

    # SUMMARY
    y -= 40

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "SUMMARY")

    y -= 20

    p.setFont("Helvetica", 11)
    p.drawString(50, y, resume.summary[:80])

    # SKILLS
    y -= 40

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "SKILLS")

    y -= 20

    p.setFont("Helvetica", 11)
    p.drawString(50, y, resume.skills[:80])

    # EDUCATION
    y -= 40

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "EDUCATION")

    y -= 20

    p.setFont("Helvetica", 11)
    p.drawString(50, y, resume.education[:80])

    # EXPERIENCE
    y -= 40

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "EXPERIENCE")

    y -= 20

    p.setFont("Helvetica", 11)
    p.drawString(50, y, resume.experience[:80])

    # PROJECTS
    y -= 40

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "PROJECTS")

    y -= 20

    p.setFont("Helvetica", 11)
    p.drawString(50, y, resume.projects[:80])

    # CERTIFICATIONS
    y -= 40

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "CERTIFICATIONS")

    y -= 20

    p.setFont("Helvetica", 11)
    p.drawString(50, y, resume.certifications[:80])

    # ACHIEVEMENTS
    y -= 40

    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "ACHIEVEMENTS")

    y -= 20

    p.setFont("Helvetica", 11)
    p.drawString(50, y, resume.achievements[:80])

    p.showPage()
    p.save()

    return response


# -------------------------
# REGISTER
# -------------------------
def register_page(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(
            username=username
        ).exists():

            User.objects.create_user(
                username=username,
                password=password
            )

            return redirect('/login/')

        else:

            return HttpResponse(
                "Username already exists"
            )

    return render(
        request,
        'builder/register.html'
    )


# -------------------------
# LOGIN
# -------------------------
def login_page(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/')

        else:

            return HttpResponse(
                "Invalid username or password"
            )

    return render(
        request,
        'builder/login.html'
    )


# -------------------------
# LOGOUT
# -------------------------
def logout_page(request):

    logout(request)

    return redirect('/login/')


# -------------------------
# EDIT RESUME
# -------------------------
@login_required(login_url='/login/')
def edit_resume(request, id):

    resume = Resume.objects.get(
        id=id,
        user=request.user
    )

    if request.method == 'POST':

        resume.full_name = request.POST.get('full_name')
        resume.email = request.POST.get('email')
        resume.phone = request.POST.get('phone')
        resume.address = request.POST.get('address')
        resume.role = request.POST.get('role')
        resume.education = request.POST.get('education')
        resume.experience = request.POST.get('experience')
        resume.skills = request.POST.get('skills')
        resume.projects = request.POST.get('projects')
        resume.certifications = request.POST.get('certifications')
        resume.achievements = request.POST.get('achievements')

        resume.save()

        return redirect('/dashboard/')

    return render(
        request,
        'builder/edit_resume.html',
        {'resume': resume}
    )