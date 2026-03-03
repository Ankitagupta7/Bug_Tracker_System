from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q, Count
from django.http import JsonResponse
from django.utils import timezone
from .models import Bug, Project, Comment, BugActivity
from .forms import BugForm, ProjectForm, CommentForm, BugFilterForm, RegisterForm


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def dashboard(request):
    user = request.user
    my_bugs = Bug.objects.filter(assignee=user).exclude(status='closed')
    reported_bugs = Bug.objects.filter(reporter=user)
    projects = Project.objects.filter(
        Q(created_by=user) | Q(members=user)
    ).distinct()

    # Stats
    stats = {
        'total_bugs': Bug.objects.count(),
        'open_bugs': Bug.objects.filter(status='open').count(),
        'in_progress': Bug.objects.filter(status='in_progress').count(),
        'resolved_today': Bug.objects.filter(
            status='resolved',
            resolved_at__date=timezone.now().date()
        ).count(),
        'critical_bugs': Bug.objects.filter(priority='critical').exclude(status='closed').count(),
        'my_assigned': my_bugs.count(),
    }

    recent_bugs = Bug.objects.select_related('project', 'reporter', 'assignee').order_by('-created_at')[:10]
    recent_activities = BugActivity.objects.select_related('bug', 'user').order_by('-created_at')[:10]

    # Bugs by status for chart
    status_data = Bug.objects.values('status').annotate(count=Count('status'))
    priority_data = Bug.objects.values('priority').annotate(count=Count('priority'))

    return render(request, 'bugs/dashboard.html', {
        'stats': stats,
        'my_bugs': my_bugs[:5],
        'recent_bugs': recent_bugs,
        'projects': projects,
        'recent_activities': recent_activities,
        'status_data': list(status_data),
        'priority_data': list(priority_data),
    })


@login_required
def bug_list(request):
    form = BugFilterForm(request.GET)
    bugs = Bug.objects.select_related('project', 'reporter', 'assignee').all()

    if form.is_valid():
        search = form.cleaned_data.get('search')
        status = form.cleaned_data.get('status')
        priority = form.cleaned_data.get('priority')
        bug_type = form.cleaned_data.get('bug_type')
        project = form.cleaned_data.get('project')
        assignee = form.cleaned_data.get('assignee')

        if search:
            bugs = bugs.filter(Q(title__icontains=search) | Q(description__icontains=search))
        if status:
            bugs = bugs.filter(status=status)
        if priority:
            bugs = bugs.filter(priority=priority)
        if bug_type:
            bugs = bugs.filter(bug_type=bug_type)
        if project:
            bugs = bugs.filter(project=project)
        if assignee:
            bugs = bugs.filter(assignee=assignee)

    return render(request, 'bugs/bug_list.html', {'bugs': bugs, 'form': form})


@login_required
def bug_detail(request, pk):
    bug = get_object_or_404(Bug, pk=pk)
    comments = bug.comments.select_related('author').all()
    attachments = bug.attachments.all()
    activities = bug.activities.select_related('user').all()
    comment_form = CommentForm()

    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.bug = bug
            comment.author = request.user
            comment.save()
            BugActivity.objects.create(
                bug=bug,
                user=request.user,
                action=f"Added a comment"
            )
            messages.success(request, 'Comment added!')
            return redirect('bug_detail', pk=pk)

    return render(request, 'bugs/bug_detail.html', {
        'bug': bug,
        'comments': comments,
        'attachments': attachments,
        'activities': activities,
        'comment_form': comment_form,
    })


@login_required
def bug_create(request):
    if request.method == 'POST':
        form = BugForm(request.POST)
        if form.is_valid():
            bug = form.save(commit=False)
            bug.reporter = request.user
            bug.save()
            BugActivity.objects.create(
                bug=bug,
                user=request.user,
                action=f"Created bug: {bug.title}"
            )
            messages.success(request, f'Bug #{bug.id} created successfully!')
            return redirect('bug_detail', pk=bug.pk)
    else:
        form = BugForm()
    return render(request, 'bugs/bug_form.html', {'form': form, 'title': 'Report New Bug'})


@login_required
def bug_edit(request, pk):
    bug = get_object_or_404(Bug, pk=pk)
    old_status = bug.status
    if request.method == 'POST':
        form = BugForm(request.POST, instance=bug)
        if form.is_valid():
            updated_bug = form.save()
            if old_status != updated_bug.status:
                BugActivity.objects.create(
                    bug=updated_bug,
                    user=request.user,
                    action=f"Changed status from {old_status} to {updated_bug.status}"
                )
            else:
                BugActivity.objects.create(
                    bug=updated_bug,
                    user=request.user,
                    action="Updated bug details"
                )
            messages.success(request, 'Bug updated successfully!')
            return redirect('bug_detail', pk=bug.pk)
    else:
        form = BugForm(instance=bug)
    return render(request, 'bugs/bug_form.html', {'form': form, 'title': 'Edit Bug', 'bug': bug})


@login_required
def bug_delete(request, pk):
    bug = get_object_or_404(Bug, pk=pk)
    if request.method == 'POST':
        bug.delete()
        messages.success(request, 'Bug deleted successfully!')
        return redirect('bug_list')
    return render(request, 'bugs/bug_confirm_delete.html', {'bug': bug})


@login_required
def project_list(request):
    projects = Project.objects.filter(
        Q(created_by=request.user) | Q(members=request.user)
    ).distinct().annotate(bug_count=Count('bugs'))
    return render(request, 'bugs/project_list.html', {'projects': projects})


@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.created_by = request.user
            project.save()
            form.save_m2m()
            messages.success(request, 'Project created successfully!')
            return redirect('project_list')
    else:
        form = ProjectForm()
    return render(request, 'bugs/project_form.html', {'form': form, 'title': 'New Project'})


@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    bugs = project.bugs.select_related('reporter', 'assignee').all()
    form = BugFilterForm(request.GET)
    if form.is_valid():
        status = form.cleaned_data.get('status')
        priority = form.cleaned_data.get('priority')
        if status:
            bugs = bugs.filter(status=status)
        if priority:
            bugs = bugs.filter(priority=priority)
    return render(request, 'bugs/project_detail.html', {
        'project': project,
        'bugs': bugs,
        'form': form,
    })


@login_required
def update_bug_status(request, pk):
    if request.method == 'POST':
        bug = get_object_or_404(Bug, pk=pk)
        new_status = request.POST.get('status')
        if new_status in dict(Bug.STATUS_CHOICES):
            old_status = bug.status
            bug.status = new_status
            bug.save()
            BugActivity.objects.create(
                bug=bug,
                user=request.user,
                action=f"Changed status from {old_status} to {new_status}"
            )
            return JsonResponse({'success': True, 'status': new_status})
    return JsonResponse({'success': False})
