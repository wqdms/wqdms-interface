from django.contrib import admin
from django.apps import apps
from django.conf import settings
from import_export.admin import ImportExportModelAdmin

if (
    not hasattr(settings, "WQDMS_DASHBOARD_DISABLE_ADMIN")
    or settings.WQDMS_DASHBOARD_DISABLE_ADMIN is False
):
    app_models = apps.get_app_config("dashboard").get_models()

    for model in app_models:
        # Create a dynamic Admin class
        class DynamicAdmin(ImportExportModelAdmin):
            verbose_name = model.__name__
            list_display = [field.name for field in model._meta.fields]
            if hasattr(model, "size"):
                readonly_fields = ["size"]
            if hasattr(model, "content"):
                list_display.remove("content")
                exclude = ["content"]

        try:
            admin.site.register(model, DynamicAdmin)
        except admin.sites.AlreadyRegistered:
            pass
