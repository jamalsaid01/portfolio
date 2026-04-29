from django.shortcuts import render, redirect
from django.core.mail import EmailMultiAlternatives
from django.conf import settings

from .models import Project


def home(request):
    """
    SaaS-style Portfolio Home View
    - Ensures default project exists
    - Displays projects
    - Handles contact form with HTML email
    """

    # Ensure default project exists
    Project.objects.get_or_create(
        title="SkillSwap",
        defaults={
            "description": "A web-based platform enabling peer-to-peer skill exchange within communities.",
            "tech_stack": "Python, Django, SQL, HTML/CSS",
            "github_link": "https://github.com/jamalsaid01/skillswap.git",
        },
    )

    projects = Project.objects.all()

    # CONTACT FORM HANDLER
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and message:

            subject = f"Portfolio Message from {name}"

            # HTML EMAIL (PROFESSIONAL SAAS STYLE)
            html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background: #0f172a;
            margin: 0;
            padding: 20px;
            color: #e2e8f0;
        }}

        .container {{
            max-width: 600px;
            margin: auto;
            background: #1e293b;
            padding: 25px;
            border-radius: 12px;
            border: 1px solid #334155;
        }}

        h2 {{
            color: #38bdf8;
        }}

        h3 {{
            color: #38bdf8;
        }}

        p {{
            font-size: 14px;
            line-height: 1.6;
            color: #cbd5e1;
        }}

        .footer {{
            margin-top: 20px;
            font-size: 12px;
            color: #94a3b8;
        }}
    </style>
</head>

<body>

<div class="container">

    <h2>📩 New Portfolio Message</h2>

    <p><b>Name:</b> {name}</p>
    <p><b>Email:</b> {email}</p>
    <p><b>Phone:</b> {phone}</p>

    <hr style="border:1px solid #334155;">

    <h3>Message</h3>
    <p>{message}</p>

    <div class="footer">
        Sent from Mwalimu Said Bhahati Portfolio System
    </div>

</div>

</body>
</html>
"""

            email = EmailMultiAlternatives(
                subject=subject,
                body=message,  # fallback plain text
                from_email=settings.EMAIL_HOST_USER,
                to=[settings.EMAIL_HOST_USER],
            )

            email.attach_alternative(html_content, "text/html")
            email.send()

        return redirect("home")

    # CONTEXT FOR TEMPLATE
    context = {
        "name": "Mwalimu Said Bhahati",
        "role": "Junior Backend Developer",
        "location": "Mombasa, Kenya",
        "email": "mwalimubhahati@gmail.com",
        "github": "https://github.com/jamalsaid01",
        "about": "Backend developer focused on scalable systems using Django, Python, and SQL.",
        "projects": projects,
    }

    return render(request, "core/index.html", context)