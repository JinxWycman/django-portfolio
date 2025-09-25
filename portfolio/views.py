from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Project

class ProjectListView(ListView):
    model = Project
    template_name = 'portfolio/index.html'
    context_object_name = 'projects'
    ordering = ['-featured', '-created_at']

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'portfolio/detail.html'
    context_object_name = 'project'
# Create your views here.
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Get form data
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            message = form.cleaned_data["message"]

            # Create email subject & body
            subject = f"New Contact Form Submission from {name}"
            body = f"Message from {name} ({email}):\n\n{message}"

            # Send the email
            send_mail(
                subject,
                body,
                settings.DEFAULT_FROM_EMAIL,
                ["your_email@example.com"],  # <-- replace with your email
                fail_silently=False,
            )

            return redirect("contact_success")  # a "thank you" page
    else:
        form = ContactForm()

    return render(request, "portfolio/contact.html", {"form": form})


def contact_success(request):
    return render(request, "portfolio/contact_success.html")