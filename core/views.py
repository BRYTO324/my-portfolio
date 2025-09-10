from django.shortcuts import render, redirect
from django.core.mail import send_mail, BadHeaderError
from django.http import HttpResponse, HttpResponseRedirect
from django.conf import settings
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Project, Service, Testimonial, Skill, ContactSubmission, SiteConfiguration
from .forms import ContactForm

def home(request):
    config = SiteConfiguration.load()
    featured_projects = Project.objects.filter(featured=True)[:3]
    skills = Skill.objects.all()
    
    context = {
        'config': config,
        'featured_projects': featured_projects,
        'skills': skills,
    }
    return render(request, 'core/home.html', context)

def about(request):
    config = SiteConfiguration.load()
    skills = Skill.objects.all().order_by('category', 'display_order')
    
    # Group skills by category
    skill_categories = {}
    for skill in skills:
        if skill.category not in skill_categories:
            skill_categories[skill.category] = []
        skill_categories[skill.category].append(skill)
    
    context = {
        'config': config,
        'skill_categories': skill_categories,
    }
    return render(request, 'core/about.html', context)

def portfolio(request):
    config = SiteConfiguration.load()
    projects = Project.objects.all()
    
    # Get filter from request
    project_type = request.GET.get('type', 'all')
    if project_type != 'all':
        projects = projects.filter(project_type=project_type)
    
    # Pagination
    paginator = Paginator(projects, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'config': config,
        'projects': page_obj,
        'current_filter': project_type,
    }
    return render(request, 'core/portfolio.html', context)

def services(request):
    config = SiteConfiguration.load()
    services = Service.objects.all()
    testimonials = Testimonial.objects.filter(featured=True)
    
    context = {
        'config': config,
        'services': services,
        'testimonials': testimonials,
    }
    return render(request, 'core/services.html', context)

def contact(request):
    config = SiteConfiguration.load()
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # Save the submission
            submission = form.save(commit=False)
            
            # Capture additional data
            if request.META.get('HTTP_X_FORWARDED_FOR'):
                submission.ip_address = request.META.get('HTTP_X_FORWARDED_FOR').split(',')[0]
            else:
                submission.ip_address = request.META.get('REMOTE_ADDR')
            
            submission.user_agent = request.META.get('HTTP_USER_AGENT', '')[:500]
            submission.save()
            
            # Send email notification
            try:
                send_mail(
                    subject=f"New Contact Form Submission: {submission.subject}",
                    message=f"""
                    Name: {submission.name}
                    Email: {submission.email}
                    Subject: {submission.subject}
                    Message: {submission.message}
                    
                    IP Address: {submission.ip_address}
                    User Agent: {submission.user_agent}
                    """,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[config.contact_email],
                    fail_silently=False,
                )
            except BadHeaderError:
                pass
            
            messages.success(request, 'Your message has been sent successfully! I will get back to you soon.')
            return redirect('contact')
    else:
        form = ContactForm()
    
    context = {
        'config': config,
        'form': form,
    }
    return render(request, 'core/contact.html', context)

def project_detail(request, slug):
    config = SiteConfiguration.load()
    
    try:
        project = Project.objects.get(slug=slug)
        related_projects = Project.objects.exclude(id=project.id).filter(project_type=project.project_type)[:3]
    except Project.DoesNotExist:
        return redirect('portfolio')
    
    context = {
        'config': config,
        'project': project,
        'related_projects': related_projects,
    }
    return render(request, 'core/project_detail.html', context)