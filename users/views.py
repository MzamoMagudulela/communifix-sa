from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from .translations import LANGUAGES
from reports.models import Issue

def landing_page(request):
    if request.method == 'POST':
        lang = request.POST.get('language')
        if lang in LANGUAGES:
            request.session['lang'] = lang
            messages.success(request, 'Language updated successfully.')
            return redirect('login') 
            
    total_issues = Issue.objects.count()
    resolved_issues = Issue.objects.filter(status='Resolved').count()
    
    return render(request, 'users/landing.html', {
        'languages': LANGUAGES,
        'total_issues': total_issues,
        'resolved_issues': resolved_issues,
    })

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful. Welcome!')
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})
