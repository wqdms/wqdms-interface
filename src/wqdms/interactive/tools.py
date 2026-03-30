# create a ipywidget drop down selection for django.db models field classes
import os
import django
import ipywidgets as widgets
from django.db import models
from wqdms.enable_django import setup_django
from django.core.management import call_command
import shutil

setup_django()


class ER:
    """Error class"""

    @property
    def call():
        raise Exception("Error: No field found")


class DjangoFieldDropdown:
    def __init__(self):
        # 1 add field parameters in plain python string
        self.parameters = widgets.Textarea(
            value="blank=True, null=True",
            disabled=False,
            style={"description_width": "initial"},
            layout={"width": "max-content"},
            placeholder="Enter field parameters in plain python string",
        )
        self.field_label = widgets.Textarea(
            placeholder="Field Name",
            layout={"width": "max-content"},
        )
        # 2. Extract all field classes from django.db.models
        # We filter for names that start with uppercase and end with "Field"
        self.field_classes = sorted(
            [
                name
                for name in dir(models)
                if isinstance(getattr(models, name), type)
                and (name.endswith("Field") or name == "ForeignKey")
                and not name.startswith("_")
            ]
        )

        # 3. Create the dropdown widget
        self.field_dropdown = widgets.Dropdown(
            options=self.field_classes,
            disabled=False,
            style={"description_width": "initial"},
            layout={"width": "max-content"},
        )

        # 4. Optional: Create an output area to show details of the selected field
        self.output = widgets.Output()

        def on_change(change):
            if change["type"] == "change" and change["name"] == "value":
                with self.output:
                    self.output.clear_output()
                    self.field_name = change["new"]
                    self.field_class = getattr(models, self.field_name)
                    self.info = f"{self.field_name}({self.parameters.value})"
                    self.info += (
                        self.field_class.__doc__.strip().split("\\n")[0]
                        if self.field_class.__doc__
                        else ""
                    )

                    try:
                        self.info += "\n" + str(
                            self.field_class.description
                            if hasattr(self.field_class, "description")
                            else ""
                        )
                    except Exception as e:
                        pass

                    print(self.info)

        self.field_dropdown.observe(on_change)

        # 5. Layout interface and display the widget
        display(
            widgets.HBox(
                [
                    self.field_label,
                    self.field_dropdown,
                    self.parameters,
                    self.output,
                ]
            )
        )


class Model:
    def __init__(
        self,
        name,
        amount_fields: int = 4,
        api_name: str = "interactive",
        app_label: str = "endpoint",
    ):
        self.error = None
        self.api_name = api_name
        self.app_label = app_label
        self.name = name
        self.amount_fields = amount_fields
        self.header_fields = widgets.Label(value="Model Fields:")
        self.header_parameters = widgets.Label(value="Parameters:")
        self.header_info = widgets.Label(value="Info:")

        # 6 buttons
        self.render_button = widgets.Button(description="Render")
        self.launch_button = widgets.Button(description="Launch")
        self.render_button.on_click(self.render)
        self.launch_button.on_click(self.launch)
        self.reset_button = widgets.Button(description="Reset")
        self.reset_button.on_click(self.reset_interactive)
        self.migrate_button = widgets.Button(description="Migrate")
        self.migrate_button.on_click(self.migrate)
        self.tmp = widgets.HTML("")

        display(
            widgets.HBox(
                [
                    self.launch_button,
                    self.reset_button,
                    self.migrate_button,
                ]
            )
        )
        display(
            widgets.HBox(
                [
                    widgets.VBox(
                        [
                            self.render_button,
                            self.tmp,
                        ]
                    ),
                ]
            )
        )
        display(
            widgets.HTML(
                f"""
                <style>
                    .widget-hbox {{
                        padding: 12px;
                    }}
                    table {{
                        border-collapse: collapse;
                        text-align: left;
                        margin-left: 12px;

                    }}
                    th, td {{
                        width: 200px;
                    }}
                        

                </style>
                <table>
                    <tr>
                        <th>Name</th>
                        <th>Data Type</th>
                        <th>Parameters</th>
                        <th>Info</th>
                    </tr>
                    <tr>
                </table>
                """
            ),
        )

        for i, field in enumerate(range(1, self.amount_fields + 1), start=1):
            setattr(self, f"field_{i}", DjangoFieldDropdown())

    def render(self, *args, **kwargs):
        if self.tmp.value:
            self.tmp.value = ""
        else:
            self.tmp.value = f"<style>width: 100%;height: 100%;</style><br><pre>{self.get_all_templates()}</pre>"

    def launch(self, *args, **kwargs):
        self.error = None
        self.launch_interactive(self.app_label)

    def __str__(self):
        return self.name

    def get_model_templte(self, meta_class="models.Model"):
        string = f"class {self.name}({meta_class}):\n    '''auto generated model'''\n\n    class Meta:\n        app_label = 'interactive'\n\n"
        # add also parameters like TextField(blank=True, null=True)
        try:
            for i, field in enumerate(range(1, self.amount_fields + 1), start=1):
                label = getattr(self, f"field_{i}", ER.call).field_label.value
                if not label:
                    ER.call
                string += f"    {label} = models.{getattr(self, f'field_{i}', 'Error').field_class.__name__}({getattr(self, f'field_{i}', 'Error').parameters.value})\n"
            return string
        except Exception as e:
            self.error = f"Error: {e}"
            return self.error

    def get_serializer_template(self, meta_class="serializers.ModelSerializer"):
        string = f"class {self.name}Serializer({meta_class}):\n    '''auto generated serializer'''\n\n"
        string += f"    class Meta:\n        model = {self.name}\n        fields = '__all__'\n\n"
        return string

    def get_viewset_template(self, meta_class="viewsets.ModelViewSet"):
        string = f"class {self.name}ViewSet({meta_class}):\n    '''auto generated viewset'''\n\n"
        string += f"    serializer_class = {self.name}Serializer\n"
        string += "    permission_classes = [permissions.IsAuthenticated]\n"
        string += (
            "    filterset_fields = set_filterset_fields_exclude(serializer_class)\n"
        )
        string += '    search_fields = filterset_fields + ["id"]\n'
        string += "    def get_queryset(self):\n"
        string += "        return self.serializer_class.Meta.model.objects.all()\n"
        return string

    def get_urls_template(self):
        string = f"router.register(r'{self.name.lower()}', {self.name}ViewSet, basename='{self.name.lower()}')\n"
        return string

    def get_dependencies_template(self):
        return f""" # auto generated wqdms
from django.db import models
from rest_framework import serializers, viewsets, permissions, routers
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, renderers, response, status
from rest_framework.viewsets import mixins
from django.db.models import Q
from dashboard.views import set_filterset_fields_exclude
from django.urls import path, include
from django.conf import settings
router = routers.DefaultRouter()

"""

    def get_all_templates(self):
        string = f""" # auto generated model endpoints
{self.get_dependencies_template()}
{self.get_model_templte()}
{self.get_serializer_template()}
{self.get_viewset_template()}
{self.get_urls_template()}
urlpatterns =router.urls
"""
        # log to jupyter console
        display(widgets.HTML(f"<pre>{string}</pre>"))
        return string

    def create_model(self, name):
        with open(f"{name}/models.py", "w") as f:

            f.write(
                f"""
from django.db import models
{self.get_model_templte()}
"""
            )

    def create_serializer(self, app_label):
        with open(f"{app_label}/serializers.py", "w") as f:
            f.write(
                f"""
from rest_framework import serializers
from .models import {self.name}
{self.get_serializer_template()}
"""
            )

    def create_viewset(self, app_label):
        with open(f"{app_label}/views.py", "w") as f:
            f.write(
                f"""
from rest_framework import viewsets, permissions
from dashboard.views import set_filterset_fields_exclude
from .models import {self.name}
from .serializers import {self.name}Serializer
{self.get_viewset_template()}
"""
            )

    def create_urls(self, app_label):
        with open(f"{app_label}/urls.py", "w") as f:
            f.write(
                f"""
from django.urls import path, include
from rest_framework import routers
from .views import {self.name}ViewSet
router = routers.DefaultRouter()
router.register(r'{self.name.lower()}', {self.name}ViewSet, basename='{self.name.lower()}')
urlpatterns = router.urls
"""
            )

    def update_models(self, app_label):
        with open(f"{app_label}/models.py", "a") as f:
            f.write(f"{self.get_model_templte()}")

    def update_serializer(self, app_label):
        with open(f"{app_label}/serializers.py", "a") as f:
            f.write(
                f"""from .models import {self.name}\n{self.get_serializer_template()}"""
            )

    def update_viewset(self, app_label):

        with open(f"{app_label}/views.py", "a") as f:
            f.write(
                f"""from .models import {self.name}\nfrom .serializers import {self.name}Serializer\n{self.get_viewset_template()}"""
            )

    def update_urls(self, app_label):
        with open(f"{app_label}/urls.py", "a") as f:
            f.write(
                f"""from .views import {self.name}ViewSet\nrouter.register(r'{self.name.lower()}', {self.name}ViewSet, basename='{self.name.lower()}')\nurlpatterns = router.urls"""
            )

    def create_app(self, app_label):
        if not app_label:
            app_label = self.app_label
        if not os.path.exists(app_label):
            call_command("startapp", app_label)
            self.create_model(app_label)
            self.create_serializer(app_label)
            self.create_viewset(app_label)
            self.create_urls(app_label)
            self.update_interactive(app_label)

    def update_app(self, app_label, *args, **kwargs):
        if not app_label:
            app_label = self.app_label
        if os.path.exists(app_label):
            self.update_models(app_label)
            self.update_serializer(app_label)
            self.update_viewset(app_label)
            self.update_urls(app_label)
            self.update_interactive(app_label)

    def update_interactive(self, app_label, *args, **kwargs):
        with open("models.py", "r") as f:
            tmp = f"from .{app_label}.models import *\n"
            if tmp not in f.read():
                f.close()
                with open("models.py", "a") as ff:
                    ff.write(tmp)
        with open("urls.py", "r") as f:
            include = f"urlpatterns += [path('{self.api_name}/', include('interactive.{app_label}.urls'))]"
            if include not in f.read():
                f.close()
                with open("urls.py", "a") as ff:
                    ff.write(include)

    def launch_interactive(self, app_label, *args, **kwargs):
        if not app_label:
            app_label = self.app_label
        try:
            self.get_all_templates()
            if self.error is None:
                self.create_app(app_label)

                call_command("makemigrations")
                call_command("migrate")

        except Exception as e:
            print(f"Error: {e}")
            self.reset_interactive()

    def reset_interactive(self, *args, **kwargs):
        try:
            os.remove(f"{self.app_label}/apps.py")
            os.remove(f"{self.app_label}/admin.py")
            shutil.rmtree(f"{self.app_label}/migrations")
            shutil.rmtree("migrations")
            os.mkdir("migrations")
            with open("migrations/__init__.py", "w") as f:
                f.write("")
        except Exception as e:
            print(f"Error: {e}")
        try:
            with open("models.py", "w") as f:
                f.write("from django.db import models\n")
        except Exception as e:
            print(f"Error: {e}")
        try:
            with open("urls.py", "w") as f:
                f.write("from django.urls import path, include\n")
                f.write("urlpatterns = []\n")
        except Exception as e:
            print(f"Error: {e}")
        try:
            shutil.rmtree(self.app_label)
        except Exception as e:
            print(f"Error: {e}")
        try:
            shutil.rmtree("migrations")
        except Exception as e:
            print(f"Error: {e}")

        try:
            os.mkdir("migrations")
            with open("migrations/__init__.py", "w") as f:
                f.write("")
        except Exception as e:
            print(f"Error: {e}")

    def migrate(self, *args, **kwargs):
        call_command("makemigrations")
        call_command("migrate")
