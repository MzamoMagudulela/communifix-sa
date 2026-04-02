from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Issue, IssueComment
from .forms import IssueForm

@login_required
def dashboard(request):
    return render(request, 'reports/dashboard.html')

@login_required
def report_issue(request):
    if request.method == 'POST':
        form = IssueForm(request.POST)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.reporter = request.user
            issue.save()
            messages.success(request, 'Issue reported successfully!')
            return redirect('check_status')
    else:
        form = IssueForm()
    return render(request, 'reports/report_issue.html', {'form': form})

@login_required
def check_status(request):
    issues = Issue.objects.filter(reporter=request.user)
    return render(request, 'reports/check_status.html', {'issues': issues})

@login_required
def admin_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to view this page.')
        return redirect('dashboard')
    
    issues = Issue.objects.all()
    status_choices = Issue.STATUS_CHOICES
    return render(request, 'reports/admin_dashboard.html', {
        'issues': issues,
        'status_choices': status_choices
    })

@login_required
def update_status(request, issue_id):
    if not request.user.is_staff:
        return redirect('dashboard')
        
    issue = get_object_or_404(Issue, id=issue_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status:
            issue.status = new_status
            issue.save()
            messages.success(request, f'Status for "{issue.title}" updated to {new_status}.')
    return redirect('admin_dashboard')

@login_required
def issue_detail(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)
    if not request.user.is_staff and issue.reporter != request.user:
        messages.error(request, 'You do not have permission to view this issue.')
        return redirect('dashboard')
        
    if request.method == 'POST':
        comment_text = request.POST.get('comment')
        if comment_text:
            IssueComment.objects.create(issue=issue, user=request.user, comment=comment_text)
            messages.success(request, 'Comment added successfully.')
            return redirect('issue_detail', issue_id=issue.id)
            
    comments = issue.comments.all()
    return render(request, 'reports/issue_detail.html', {'issue': issue, 'comments': comments})
