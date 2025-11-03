from django.contrib import admin

# Register your models here.

@admin.action(description="Soft delete selected")
def soft_delete(modeladmin, request, queryset):
    queryset.delete()

@admin.action(description="Restore selected")
def restore(modeladmin, request, queryset):
    for obj in queryset:
        obj.restore()

@admin.action(description="Hard delete selected (danger)")
def hard_delete(modeladmin, request, queryset):
    queryset.all_objects().hard_delete() if hasattr(queryset, 'hard_delete') else [o.hard_delete() for o in queryset]

class SoftDeleteAdmin(admin.ModelAdmin):
    action = [soft_delete, restore, hard_delete]

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if hasattr(self.model, 'all_objects'):
            return self.model.all_objects.all()
        return qs
    
    list_filter = ('is_deleted',)
    readonly_fields = ('is_deleted', 'deleted_at', 'created_at', 'updated_at')
