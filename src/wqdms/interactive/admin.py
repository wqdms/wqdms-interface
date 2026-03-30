from django.contrib import admin
from django.apps import apps
from django.conf import settings
from import_export.admin import ImportExportModelAdmin


app_models = apps.get_app_config("interactive").get_models()

for model in app_models:
    # Create a dynamic Admin class
    class DynamicAdmin(ImportExportModelAdmin):
        verbose_name = model.__name__
        list_display = [field.name for field in model._meta.fields]

    try:
        admin.site.register(model, DynamicAdmin)
    except admin.sites.AlreadyRegistered:
        pass
