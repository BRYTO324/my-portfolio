from django.contrib import admin
from django.utils.html import format_html
from .models import Project, Service, Testimonial, Skill, ContactSubmission, SiteConfiguration

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'project_type', 'featured', 'completion_date', 'display_order']
    list_filter = ['project_type', 'featured', 'completion_date']
    list_editable = ['featured', 'display_order']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['created', 'updated']
    
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'description', 'detailed_description')
        }),
        ('Project Details', {
            'fields': ('project_type', 'technologies', 'completion_date')
        }),
        ('Media & Links', {
            'fields': ('image', 'image_alt', 'live_url', 'github_url')
        }),
        ('Settings', {
            'fields': ('featured', 'display_order')
        }),
        ('Metadata', {
            'fields': ('created', 'updated'),
            'classes': ('collapse',)
        })
    )

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title', 'display_order']
    list_editable = ['display_order']
    search_fields = ['title', 'description']

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['client_name', 'client_position', 'client_company', 'rating', 'featured', 'display_order']
    list_filter = ['featured', 'rating']
    list_editable = ['featured', 'display_order']
    search_fields = ['client_name', 'content']

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'display_order']
    list_filter = ['category']
    list_editable = ['proficiency', 'display_order']
    search_fields = ['name']

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'status', 'created']
    list_filter = ['status', 'created']
    readonly_fields = ['name', 'email', 'subject', 'message', 'ip_address', 'user_agent', 'created']
    list_editable = ['status']
    
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        if obj:
            return True
        return super().has_change_permission(request, obj)

@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False