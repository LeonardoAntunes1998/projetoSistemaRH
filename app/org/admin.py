"""Django admin models for org app."""
from django.contrib import admin
from .models import Department, JobPosition, Unit, DocumentType, ProcessStage, RequestType


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'manager', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)


@admin.register(JobPosition)
class JobPositionAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'is_active')
    search_fields = ('name',)
    list_filter = ('department', 'is_active')


@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'state', 'manager')
    search_fields = ('name', 'city')
    list_filter = ('state',)


@admin.register(DocumentType)
class DocumentTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'is_required')
    search_fields = ('name', 'code')


@admin.register(ProcessStage)
class ProcessStageAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'is_active')
    ordering = ('order',)


@admin.register(RequestType)
class RequestTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name',)
