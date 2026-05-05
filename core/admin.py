from django.contrib import admin
from .models import (
    ContactMessage,
    HomePage, AboutPage, CoreValue,
    PlatformPage, PlatformFeature,
    PortfolioPage, PortfolioFeature,
)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'club_name', 'email', 'created_at', 'read']
    list_filter = ['read']
    readonly_fields = ['created_at']


class SingletonAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HomePage)
class HomePageAdmin(SingletonAdmin):
    fieldsets = [
        ('Hero', {'fields': ['hero_headline', 'hero_subtext', 'hero_btn_primary', 'hero_btn_secondary']}),
        ('Problem Section', {'fields': [
            'problem_title', 'problem_subtitle',
            'problem_1_icon', 'problem_1_title', 'problem_1_text',
            'problem_2_icon', 'problem_2_title', 'problem_2_text',
            'problem_3_icon', 'problem_3_title', 'problem_3_text',
        ]}),
        ('Feature Pillars', {'fields': [
            'feature_title', 'feature_subtitle',
            'feature_1_icon', 'feature_1_title', 'feature_1_text',
            'feature_2_icon', 'feature_2_title', 'feature_2_text',
            'feature_3_icon', 'feature_3_title', 'feature_3_text',
            'feature_4_icon', 'feature_4_title', 'feature_4_text',
        ]}),
        ('Mission Strip', {'fields': ['mission_quote', 'mission_attribution']}),
        ('Bottom CTA', {'fields': ['cta_headline', 'cta_subtext', 'cta_btn']}),
    ]


class CoreValueInline(admin.TabularInline):
    model = CoreValue
    extra = 0
    fields = ['order', 'title', 'text']


@admin.register(AboutPage)
class AboutPageAdmin(SingletonAdmin):
    inlines = [CoreValueInline]
    fieldsets = [
        ('Page Header', {'fields': ['page_header_title', 'page_header_subtitle']}),
        ('The Name', {'fields': ['the_name_title', 'the_name_body']}),
        ('Our Mission', {'fields': ['mission_title', 'mission_body']}),
        ('How We Work', {'fields': [
            'how_we_work_title',
            'how_we_work_1_lead', 'how_we_work_1_text',
            'how_we_work_2_lead', 'how_we_work_2_text',
            'how_we_work_3_lead', 'how_we_work_3_text',
        ]}),
        ('Background', {'fields': ['background_title', 'background_body']}),
        ('"What We Believe" Sidebar', {'fields': ['sidebar_title']}),
        ('Mission Strip', {'fields': ['mission_strip_quote', 'mission_strip_attribution']}),
        ('Bottom CTA', {'fields': ['cta_headline', 'cta_subtext', 'cta_btn']}),
    ]


class PlatformFeatureInline(admin.TabularInline):
    model = PlatformFeature
    extra = 0
    fields = ['order', 'emoji', 'title', 'description']


@admin.register(PlatformPage)
class PlatformPageAdmin(SingletonAdmin):
    inlines = [PlatformFeatureInline]
    fieldsets = [
        ('Page Header', {'fields': ['page_header_title', 'page_header_subtitle']}),
        ('Bottom CTA', {'fields': ['cta_headline', 'cta_subtext']}),
    ]


class PortfolioFeatureInline(admin.TabularInline):
    model = PortfolioFeature
    extra = 0
    fields = ['order', 'text']


@admin.register(PortfolioPage)
class PortfolioPageAdmin(SingletonAdmin):
    inlines = [PortfolioFeatureInline]
    fieldsets = [
        ('Page Header', {'fields': ['page_header_label', 'page_header_title', 'page_header_subtitle']}),
        ('About the Club', {'fields': ['about_title', 'about_body']}),
        ('What Was Built', {'fields': ['what_built_title', 'what_built_body']}),
        ('Key Features', {'fields': ['key_features_title']}),
        ('Demo CTA Box', {'fields': ['demo_cta_headline', 'demo_cta_subtext', 'demo_url', 'demo_btn', 'demo_note']}),
        ('Project Sidebar', {'fields': ['sidebar_client', 'sidebar_location', 'sidebar_club_type', 'sidebar_system', 'sidebar_status']}),
        ('Screenshots Section', {'fields': ['screenshots_title', 'screenshots_subtitle']}),
        ('Bottom CTA', {'fields': ['cta_headline', 'cta_subtext', 'cta_btn']}),
    ]
