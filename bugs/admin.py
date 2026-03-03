from django.contrib import admin
from .models import Bug, Project, Comment, Attachment, BugActivity


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_by', 'created_at', 'open_bugs_count']
    search_fields = ['name', 'description']
    list_filter = ['created_at']


@admin.register(Bug)
class BugAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'project', 'priority', 'status', 'bug_type', 'reporter', 'assignee', 'created_at']
    list_filter = ['priority', 'status', 'bug_type', 'project']
    search_fields = ['title', 'description']
    date_hierarchy = 'created_at'
    list_editable = ['status', 'priority', 'assignee']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['bug', 'author', 'created_at']
    list_filter = ['created_at']


@admin.register(BugActivity)
class BugActivityAdmin(admin.ModelAdmin):
    list_display = ['bug', 'user', 'action', 'created_at']
    list_filter = ['created_at']
    readonly_fields = ['created_at']
