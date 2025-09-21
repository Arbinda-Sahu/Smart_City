from django.contrib import admin
from .models import Category, Complaint, ComplaintImage, ComplaintUpdate, ComplaintRating


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)


class ComplaintImageInline(admin.TabularInline):
    model = ComplaintImage
    extra = 0


class ComplaintUpdateInline(admin.TabularInline):
    model = ComplaintUpdate
    extra = 0
    readonly_fields = ('created_at',)


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('title', 'citizen', 'category', 'urgency', 'status', 'created_at', 'priority_score')
    list_filter = ('status', 'urgency', 'category', 'created_at', 'is_public')
    search_fields = ('title', 'description', 'citizen__username', 'citizen__email')
    readonly_fields = ('created_at', 'updated_at', 'resolved_at', 'priority_score')
    inlines = [ComplaintImageInline, ComplaintUpdateInline]
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'category', 'urgency', 'status')
        }),
        ('User Information', {
            'fields': ('citizen', 'assigned_official')
        }),
        ('Location', {
            'fields': ('latitude', 'longitude', 'address')
        }),
        ('AI Analysis', {
            'fields': ('ai_category', 'ai_urgency', 'ai_confidence', 'ai_analysis'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'resolved_at'),
            'classes': ('collapse',)
        }),
        ('Settings', {
            'fields': ('is_public', 'priority_score')
        }),
    )


@admin.register(ComplaintImage)
class ComplaintImageAdmin(admin.ModelAdmin):
    list_display = ('complaint', 'caption', 'uploaded_at', 'ai_verification_score')
    list_filter = ('uploaded_at',)
    search_fields = ('complaint__title', 'caption')


@admin.register(ComplaintUpdate)
class ComplaintUpdateAdmin(admin.ModelAdmin):
    list_display = ('complaint', 'updated_by', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('complaint__title', 'updated_by__username', 'comment')
    readonly_fields = ('created_at',)


@admin.register(ComplaintRating)
class ComplaintRatingAdmin(admin.ModelAdmin):
    list_display = ('complaint', 'citizen', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('complaint__title', 'citizen__username')
    readonly_fields = ('created_at',)
