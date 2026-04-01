# portfolio/views.py
from django.shortcuts import render
from django.contrib import messages
from .models import Profile, About, SkillCategory, Project, Pet, Education, ContactInfo, SiteSettings
from .forms import ContactForm

def home(request):
    context = {
        'profile': Profile.objects.first(),
        'about': About.objects.first(),
        'skill_categories': SkillCategory.objects.prefetch_related('skills').all(),
        'projects': Project.objects.all(),
        'pets': Pet.objects.all(),
        'education': Education.objects.all(),
        'contact': ContactInfo.objects.first(),
        'settings': SiteSettings.objects.first(),
    }
    
    # Handle contact form
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your message! I\'ll get back to you soon.')
    else:
        form = ContactForm()
    
    context['form'] = form
    
    return render(request, 'flerie_app/index.html', context)