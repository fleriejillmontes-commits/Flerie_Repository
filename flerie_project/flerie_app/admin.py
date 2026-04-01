from django.contrib import admin
from django.utils.html import format_html
from .models import *


class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'tagline', 'available_for_work']
    fieldsets = (
        ('Personal Info', {
            'fields': ('name', 'tagline', 'intro', 'profile_photo', 'available_for_work')
        }),
    )


class AboutAdmin(admin.ModelAdmin):
    list_display = ['id']
    fieldsets = (
        ('Content', {
            'fields': ('background', 'goals', 'design_philosophy',
                       'development_approach', 'what_drives_me')
        }),
    )


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 3
    fields = ['name', 'proficiency', 'order']
    ordering = ['order']


class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon', 'order', 'skills_count']
    inlines = [SkillInline]

    def skills_count(self, obj):
        return obj.skills.count()

    skills_count.short_description = 'Number of Skills'


class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'order']
    list_filter = ['category']
    list_editable = ['proficiency', 'order']
    search_fields = ['name']


class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'featured', 'order', 'created_at']
    list_filter = ['status', 'featured']
    list_editable = ['order', 'featured']
    search_fields = ['title', 'description']
    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'description', 'icon', 'status', 'featured', 'order')
        }),
        ('Technologies & Links', {
            'fields': ('technologies', 'github_url', 'live_url')
        }),
        ('Media', {
            'fields': ('image',)
        }),
    )

    def save_model(self, request, obj, form, change):
        if not obj.icon:
            obj.icon = '🚀'
        super().save_model(request, obj, form, change)


class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'age', 'status', 'featured', 'order']
    list_filter = ['type', 'status', 'featured']
    list_editable = ['order', 'featured']
    search_fields = ['name', 'breed', 'description']
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'type', 'breed', 'age', 'description', 'fun_fact')
        }),
        ('Personality Stats', {
            'fields': ('chaos_level', 'cuddle_level', 'energy_level',
                       'drama_level', 'smart_level', 'chill_level')
        }),
        ('Display', {
            'fields': ('traits', 'status', 'featured', 'order', 'image')
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "No image"

    image_preview.short_description = 'Preview'


class EducationAdmin(admin.ModelAdmin):
    list_display = ['degree', 'school', 'year', 'order']
    list_editable = ['order']
    search_fields = ['degree', 'school']


class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ['email', 'location']
    fieldsets = (
        ('Contact Details', {
            'fields': ('email', 'location')
        }),
        ('Social Links', {
            'fields': ('github_url', 'linkedin_url', 'twitter_url',
                       'dribbble_url', 'instagram_url')
        }),
    )


class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']
    list_editable = ['is_read']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['name', 'email', 'subject', 'message', 'created_at']

    def has_add_permission(self, request):
        return False


class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_title']
    fieldsets = (
        ('Site Information', {
            'fields': ('site_title', 'site_description', 'favicon')
        }),
        ('Statistics', {
            'fields': ('years_experience', 'projects_count', 'clients_count')
        }),
    )

    def has_add_permission(self, request):
        # Only allow one instance
        return not SiteSettings.objects.exists()


# Register all models
admin.site.register(Profile, ProfileAdmin)
admin.site.register(About, AboutAdmin)
admin.site.register(SkillCategory, SkillCategoryAdmin)
admin.site.register(Skill, SkillAdmin)
admin.site.register(Project, ProjectAdmin)
admin.site.register(Pet, PetAdmin)
admin.site.register(Education, EducationAdmin)
admin.site.register(ContactInfo, ContactInfoAdmin)
admin.site.register(ContactMessage, ContactMessageAdmin)
admin.site.register(SiteSettings, SiteSettingsAdmin)