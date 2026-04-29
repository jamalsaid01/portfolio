from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from .models import Project, ContactMessage

@staff_member_required
def dashboard(request):
    return render(request, "admin/dashboard.html", {
        "name": "Mwalimu Said Bhahati",
        "role": "Junior Backend Developer",
        "location": "Mombasa, Kenya",
        "email": "mwalimubhahati@gmail.com",

        "projects": Project.objects.all(),
        "messages": ContactMessage.objects.all(),
        "projects_count": Project.objects.count(),
        "messages_count": ContactMessage.objects.count(),
    })