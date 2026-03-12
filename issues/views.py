from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import LandlordIssue
from .forms import IssueForm

def is_landlord(user):
    return user.is_authenticated and user.is_landlord

@user_passes_test(is_landlord)
def issue_list(request):
    issues = LandlordIssue.objects.filter(landlord=request.user).order_by('-created_at')
    return render(request, 'issues/issue_list.html', {'issues': issues})

@user_passes_test(is_landlord)
def issue_create(request):
    if request.method == 'POST':
        form = IssueForm(request.POST)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.landlord = request.user
            issue.save()
            messages.success(request, 'Issue submitted to Admin successfully.')
            return redirect('issue_list')
    else:
        form = IssueForm()
    return render(request, 'issues/issue_form.html', {'form': form})
