import base64
import mimetypes
from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils.text import get_valid_filename
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible
from rest_framework.reverse import reverse
from django_lifecycle import hook, AFTER_SAVE, BEFORE_SAVE, LifecycleModelMixin
from django.template import Template, Context
from django.template.loader import get_template

bn = {"blank": True, "null": True}


def file_to_base64(file):
    file.open()
    # Read binary data
    file_content = file.read()
    # Convert to Base64 and save to the TextField
    # .decode('utf-8') converts the byte string to a standard Python string
    b64 = base64.b64encode(file_content).decode("utf-8")
    # IMPORTANT: Close the file to avoid memory leaks
    file.close()
    return b64


def validate_file_size(file):
    """Ensure file size is limited"""
    # max_size = 2 * 1024 * 1024  # 2MB
    max_size = settings.FILE_UPLOAD_MAX_MEMORY_SIZE
    if file.size > max_size:
        raise ValidationError(
            f"File size must not exceed {round(max_size/1000000,1)} MB ."
        )


def validate_file_extension(file):
    """Ensure file extension is limted"""
    extensions = settings.ALLOWED_UPLOAD_EXTENSIONS
    if file.name.split(".")[-1] not in extensions:
        raise ValidationError(f"File extension must be one of {extensions}")


@deconstructible
class InMemoryStorage(Storage):
    """
    A storage backend that does NOT save files to disk.
    It satisfies Django's FileField requirements but throws away the data.
    """

    def _open(self, name, mode="rb", *args, **kwargs):
        from .models import Appendix

        instance = Appendix.objects.filter(id=name).first() if name else None
        if instance:
            file = ContentFile(base64.b64decode(instance.content), name=name)
            return file
        else:
            return None

    def save(self, name, *args, **kwargs):
        return name

    def url(self, name):
        if name:
            return reverse("appendix_file-detail", args=[name])
        return name

    def exists(self, name):
        from .models import Appendix

        return Appendix.objects.filter(id=name).exists()

    def size(self, name):
        from .models import Appendix

        instance = Appendix.objects.filter(id=name).first()
        if instance:
            file = ContentFile(base64.b64decode(instance.content), name=name)
            return file.size
        else:
            return 0

    def get_available_name(self, name, max_length=None):
        return name


class MetaModel(LifecycleModelMixin, models.Model):
    name = models.CharField(max_length=255, help_text="The name of the instance.")
    description = models.TextField(**bn, help_text="The description of the instance.")
    namespace = models.CharField(
        max_length=255, **bn, help_text="The namespace of the instance."
    )
    label = models.CharField(
        max_length=255, **bn, help_text="The label of the instance."
    )
    tag = models.CharField(max_length=255, **bn, help_text="The tag of the instance.")
    is_public = models.BooleanField(
        default=True, help_text="Whether the instance is public."
    )
    is_private = models.BooleanField(
        default=False, help_text="Whether the instance is private."
    )
    uri = models.URLField(**bn, help_text="The URI of the instance.")
    api = models.URLField(**bn, help_text="The REST API of the instance.")
    wiki = models.URLField(**bn, help_text="The wiki of the instance.")
    meta = models.JSONField(**bn, help_text="The meta data in json format.")
    has_owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        **bn,
        related_name="owner",
        verbose_name="owner",
    )
    has_members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        verbose_name="members",
        related_name="members",
    )

    class Meta:
        abstract = True
        unique_together = ["uri", "name", "namespace", "tag", "has_owner"]
        app_label = "dashboard"

    @property
    def admin_url(self):
        MODEL = self.__class__.__name__.lower()
        return reverse(f"admin:{self._meta.app_label}_{MODEL}_change", args=[self.id])

    @property
    def api_url(self):
        MODEL = self.__class__.__name__.lower()
        return reverse(f"{MODEL}-detail", args=[self.id])

    @property
    def model_uri(self):
        MODEL = self.__class__.__name__.lower()
        MODEL_URI = RL.URIRef(
            reverse(f"admin:{self._meta.app_label}_{MODEL}_changelist")
        )
        return MODEL_URI


class ReportCategory(MetaModel):
    has_owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="category_owner",
        verbose_name="category_owner",
    )
    has_members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        verbose_name="category_members",
        related_name="category_members",
    )

    class Meta:
        unique_together = ["name", "namespace", "tag", "has_owner"]
        abstract = True
        app_label = "dashboard"
        verbose_name = "Report Category"
        verbose_name_plural = "Report Categories"


class Appendix(MetaModel):
    """Save files as base64 encoded directly to database, limited size is {settings.FILE_UPLOAD_MAX_MEMORY_SIZE} MB"""

    name = models.CharField(max_length=255, help_text="The name of the instance.", **bn)
    label = models.CharField(max_length=255, help_text="The label of the instance.")

    class Meta:
        abstract = True
        app_label = "dashboard"
        verbose_name = "Appendix"
        verbose_name_plural = "Appendix"
        unique_together = ["name", "has_owner", "label"]

    has_owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="appendix_owner",
        verbose_name="appendix_owner",
    )
    has_members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        verbose_name="appendix_members",
        related_name="appendix_members",
    )

    content = models.TextField(**bn, help_text="base64 encoded - auto generated")
    file = models.FileField(
        storage=InMemoryStorage(),
        validators=[validate_file_size, validate_file_extension],
        help_text=f"only for upload to base64 encoded -> content max size: {settings.FILE_UPLOAD_MAX_MEMORY_SIZE} MB",
        **bn,
    )
    format = models.CharField(**bn, max_length=20, help_text="auto discover")
    size = models.IntegerField(**bn, help_text="auto discover size in bytes")
    json = models.JSONField(**bn)
    lifecycle = models.CharField(
        **bn,
        max_length=30,
        default="default",
        help_text="admin field",
        choices=[[i, i] for i in ["default", "reload", "updated"]],
    )

    def update_file_info(self, *args, **kwargs):
        self.size = self.file.size
        self.name = self.file.name
        self.file.name = str(self.id)
        self.format, _ = mimetypes.guess_type(self.name)
        if not self.format:
            ending = self.name.split(".")
            self.format = ending[-1]

    @hook(BEFORE_SAVE)
    @hook(AFTER_SAVE)
    def process_file(self, *args, **kwargs):
        if self.file and self.id:
            self.content = file_to_base64(self.file)
            self.update_file_info()

        if self.id is None and self.file:
            self.content = file_to_base64(self.file)
            self.lifecycle = "reload"

        elif self.lifecycle == "reload":
            self.lifecycle = "updated"
            self.update_file_info()
            self.save()

    def __str__(self):
        return f"{self.name} | {self.has_owner}" or str(self.id)


class Document(MetaModel):
    has_owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="document_owner",
        verbose_name="document_owner",
    )
    has_members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        verbose_name="document_members",
        related_name="document_members",
    )
    title = models.CharField(
        **bn, max_length=255, help_text="The title of the document."
    )
    subtitle = models.CharField(
        **bn, max_length=255, help_text="The subtitle of the document."
    )
    chapter_title = models.CharField(
        **bn, max_length=255, help_text="The chapter of the document."
    )
    chapter_number = models.IntegerField(
        **bn, help_text="The page number of the document."
    )
    page_number = models.IntegerField(
        **bn, help_text="The page number of the document."
    )
    content = models.TextField(**bn, help_text="base64 encoded - auto generated")
    format = models.CharField(
        **bn,
        max_length=20,
        choices=[
            [i, i] for i in ["markdown", "html", "text", "rst", "asciidoc", "csv"]
        ],
    )
    status = models.CharField(
        max_length=20,
        **bn,
        choices=[[i, i] for i in ["draft", "private", "public"]],
        default="draft",
    )
    category = models.ForeignKey(
        ReportCategory,
        on_delete=models.SET_NULL,
        related_name="document_category",
        verbose_name="document_category",
        **bn,
    )
    appendix = models.ManyToManyField(
        Appendix,
        blank=True,
        related_name="document_appendix",
        verbose_name="document_appendix",
    )

    class Meta:
        unique_together = ["name", "namespace", "tag", "has_owner"]
        abstract = True
        app_label = "dashboard"
        verbose_name = "Document"
        verbose_name_plural = "Documents"


class Report(MetaModel):
    has_owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="report_owner",
        verbose_name="report_owner",
    )
    has_members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        verbose_name="report_members",
        related_name="report_members",
    )
    title = models.CharField(**bn, max_length=255, help_text="The title of the report.")
    subtitle = models.CharField(
        **bn, max_length=255, help_text="The subtitle of the report."
    )
    abstract = models.TextField(**bn, help_text="The abstract of the report.")
    documents = models.ManyToManyField(
        Document,
        blank=True,
        related_name="report_documents",
        verbose_name="report_documents",
    )
    category = models.ForeignKey(
        ReportCategory,
        on_delete=models.SET_NULL,
        related_name="report_category",
        verbose_name="report_category",
        **bn,
    )
    appendix = models.ManyToManyField(
        Appendix,
        blank=True,
        related_name="report_appendix",
        verbose_name="report_appendix",
    )

    class Meta:
        unique_together = ["name", "namespace", "tag", "has_owner"]
        abstract = True
        app_label = "dashboard"
        verbose_name = "Report"
        verbose_name_plural = "Reports"


class WaterQualityDataSet(MetaModel):
    has_owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="water_quality_parameter_owner",
        verbose_name="water_quality_parameter_owner",
    )
    has_members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        verbose_name="water_quality_parameter_members",
        related_name="water_quality_parameter_members",
    )
    unit = models.CharField(
        **bn,
        max_length=20,
        help_text="The unit of the parameter.",
    )
    value = models.FloatField(
        **bn,
        help_text="The value of the parameter.",
    )
    timestamp = models.DateTimeField(
        **bn,
        help_text="The time when the parameter was created.",
    )
    location = models.CharField(
        **bn,
        max_length=255,
        help_text="The location of the parameter.",
    )
    latitude = models.FloatField(
        **bn,
        help_text="The latitude of the parameter.",
    )
    longitude = models.FloatField(
        **bn,
        help_text="The longitude of the parameter.",
    )
    metadata = models.JSONField(
        **bn,
        help_text="The metadata of the parameter.",
    )

    class Meta:
        abstract = True
        app_label = "dashboard"
        verbose_name = "Water Quality Data Set"
        verbose_name_plural = "Water Quality Data Sets"


class Panel(MetaModel):
    has_owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="dashboard_owner",
        verbose_name="dashboard_owner",
    )
    has_members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        verbose_name="dashboard_members",
        related_name="dashboard_members",
    )
    app = models.TextField(
        **bn,
        help_text="The application of the dashboard. Path or html/jinja2 content of the dashboard.",
    )
    context = models.JSONField(
        **bn,
        help_text="The context of the dashboard.",
    )
    is_file_template = models.BooleanField(
        **bn,
        default=False,
        help_text="The file template of the dashboard.",
    )

    class Meta:
        verbose_name = "Dashboard"
        verbose_name_plural = "Dashboards"
        abstract = True
        app_label = "dashboard"
        unique_together = ["name", "namespace", "tag", "has_owner"]


#     @hook(BEFORE_SAVE)
#     def process_app(self, *args, **kwargs):
#         if self.app:
#             if self.is_file_template:
#                 self.app = get_template(self.app).render(self.context)
#             else:
#                 context = Context(self.context)
#                 template = Template(self.app)
#                 self.app = template.render(context)


#     content_type = models.ForeignKey(
#         ContentType,
#         on_delete=models.CASCADE,
#         limit_choices_to=CONTENT_TYPE_CHOICES,
#         **bn,
#     )
#     layouts = models.ManyToManyField(Layout, blank=True)
#     object_id = models.PositiveIntegerField(**bn)
#     content_object = GenericForeignKey("content_type", "object_id")
#     queryset = models.TextField(
#         **bn, help_text="use Q object like Q(id=1), access to template context"
#     )
#     queryset_limit = models.PositiveIntegerField(default=15)
#     queryset_offset = models.PositiveIntegerField(default=0)
#     api_filter = models.JSONField(**bn)

#     class Meta:
#         indexes = [models.Index(fields=["content_type", "object_id"])]

#     def __str__(self):
#         return f"{self.content_object or ""} | {self.content_type} | {self.name}"

#     # def get_content_type_model(self):
#     #     _model = f"{self.content_type.app_label}.models.{self.content_type.model_class().__name__}"
#     #     return resolve_name(_model)

#     # def get_layout_structure(self):
#     #     _layout = {}
#     #     _fields = self.get_content_type_model()._meta.fields
#     #     _names = ["info", "table", "create"]  # TODO
#     #     for i in _names:
#     #         _layout[i] = {
#     #             "filter": self.api_filter,
#     #             "template_path": None,
#     #             "template_string": f"<div>Manage { self.content_type.app_label } { self.content_type.model }</div>",
#     #             "name": i,
#     #             "active": True,  # TODO
#     #             "fields": [
#     #                 {
#     #                     "key": ii.name,
#     #                     "type": ii.__class__.__name__,
#     #                     "required": False,
#     #                     "active": True if ii.name not in ["id"] else False,
#     #                 }
#     #                 for ii in _fields
#     #                 if self.content_type
#     #             ],
#     #         }
#     #     _layout["create"]["template_path"] = "dashboard/web/dash-iframe-form.html"
#     #     layout = [
#     #         *[_layout[i] for i in _names],
#     #         {"name": "chart", "active": False},
#     #         {"name": "map", "active": False},
#     #         {"name": "plot", "active": False},
#     #         {"name": "diagram", "active": False},
#     #     ]
#     #     return layout

#     # @hook(AFTER_CREATE)
#     # @hook(AFTER_UPDATE)
#     # def set_layout_content(self):
#     #     if self.lifecycle in ["run", "r", "reload"]:
#     #         self.api_filter = {"limit": 3, "format": "json", "search": ""}

#     #         self.layout = self.get_layout_structure()
#     #         self.lifecycle = "updated-layout"
#     #         self.save()


# class PanelCollection(MetaModel):
#     owner = models.ForeignKey(User, on_delete=models.SET_NULL, **bn)
#     private = models.BooleanField(default=True)
#     panels = models.ManyToManyField(Panel, blank=True)
#     board_order = models.JSONField(default=list, **bn)

#     user_specific_preset = models.BooleanField()
#     filter_specific_preset = models.BooleanField()
#     api_filter = models.JSONField(**bn)
#     create_preset = models.CharField(
#         max_length=100,
#         choices=[
#             [i, i]
#             for i in [
#                 "reset",
#                 "account",
#                 "hydro",
#                 "geo",
#                 "reports",
#                 "dashboard",
#                 "semantic",
#                 "sensorthings",
#                 "options",
#                 "from_label",
#                 "none",
#             ]
#         ],
#         **bn,
#     )

#     def _order_boards(self):
#         self.board_order = [i.id for i in self.panels.all()]
#         self.lifecycle = "updated-order"
#         self.save()

#     @hook(AFTER_SAVE)
#     @hook(AFTER_CREATE)
#     @hook(AFTER_UPDATE)
#     def order_boards(self):
#         if self.lifecycle in ["run", "r", "reload"]:
#             self._order_boards()

#     def create_collection(self):
#         if self.create_preset in ["geo", "hydro"]:
#             Collection(user=self.owner, request=self.request).add_geo()
#         elif self.create_preset in ["reports"]:
#             pass
#         elif self.create_preset in ["dashboard"]:
#             pass
#         elif self.create_preset in ["semantic"]:
#             pass
#         elif self.create_preset in ["sensorthings"]:
#             pass
#         elif self.create_preset in ["options"]:
#             pass
#         elif self.create_preset in ["from_label"]:
#             pass
#         elif self.create_preset in ["none"]:
#             pass
