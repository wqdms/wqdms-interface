from rest_framework import permissions
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from wqdms.dashboard import serializers
from rest_framework import filters, renderers, response, status
from rest_framework.viewsets import mixins
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from django.http import FileResponse

import base64
from django.core.files.base import ContentFile


class AppendixFileRenderer(renderers.MultiPartRenderer):
    media_type = "application/octet-stream"
    format = "file"

    def render(self, data, accepted_media_type=None, renderer_context=None):
        if "content" in data:
            file = ContentFile(base64.b64decode(data["content"]), name=data["label"])
            return file
        return ""


class DashboardRenderer(renderers.BrowsableAPIRenderer):
    template = "app.html"
    media_type = "text/html"
    fromat = "html"


def set_filterset_fields_exclude(serializer_class):
    fields = [
        "JSONField",
        "PointField",
        "MultiPointField",
        "PolygonField",
        "MultiPolygonField",
        "LineStringField",
        "MultiLineStringField",
        "GenericForeignKey",
        "FileField",
        "CompositePrimaryKey",
        "GeometryField",
        "ForeignKey",
        "OneToOneField",
        "ManyToManyField",
        "ManyToManyRel",
        "ManyToOneRel",
    ]
    result = []
    for field in serializer_class.Meta.model._meta.get_fields():
        if field.__class__.__name__ not in fields:
            result.append(field.name)

    return result


class MetaQuerySetMixin:

    def get_queryset(self):
        if self.request.user.is_superuser:
            return self.serializer_class.Meta.model.objects.all()
        elif self.request.user.is_authenticated:
            qs = self.serializer_class.Meta.model.objects.filter(
                Q(
                    Q(has_owner=self.request.user)
                    | Q(has_members__in=[self.request.user])
                    | Q(is_private=False, is_public=True)
                )
            )
            return qs
        else:
            return self.serializer_class.Meta.model.objects.filter(
                is_public=True, is_private=False
            )


class MetaViewset(MetaQuerySetMixin, ModelViewSet):
    serializer_class = None
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]


class ReportCategoryViewset(MetaViewset):
    serializer_class = serializers.ReportCategorySerializer
    filterset_fields = set_filterset_fields_exclude(serializer_class)
    search_fields = filterset_fields + ["id"]


class AppendixViewset(MetaViewset):
    serializer_class = serializers.AppendixSerializer
    filterset_fields = set_filterset_fields_exclude(serializer_class)
    search_fields = filterset_fields + ["id"]


class AppendixFileViewset(MetaQuerySetMixin, mixins.RetrieveModelMixin, GenericViewSet):
    serializer_class = serializers.AppendixFileSerializer
    filterset_fields = set_filterset_fields_exclude(serializer_class)
    search_fields = filterset_fields + ["id"]
    renderer_classes = [AppendixFileRenderer]

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance:
            serializer = self.get_serializer(instance)
            file = ContentFile(
                base64.b64decode(serializer.data["content"]),
                name=serializer.data["name"],
            )
            return FileResponse(
                file,
                as_attachment=True,
                filename=serializer.data["name"],
                content_type="application/octet-stream",
                status=status.HTTP_200_OK,
            )

        return response.Response(data="No data", status=status.HTTP_404_NOT_FOUND)

    def get_queryset(self):
        if self.request.user.is_superuser:
            return self.serializer_class.Meta.model.objects.all()
        elif self.request.user.is_authenticated:
            qs = self.serializer_class.Meta.model.objects.filter(
                Q(
                    Q(has_owner=self.request.user)
                    | Q(has_members__in=[self.request.user])
                    | Q(is_private=False, is_public=True)
                )
            )
            return qs
        else:
            return self.serializer_class.Meta.model.objects.filter(
                is_public=True, is_private=False
            )


class ReportViewset(MetaViewset):
    serializer_class = serializers.ReportSerializer
    filterset_fields = set_filterset_fields_exclude(serializer_class)
    search_fields = filterset_fields + ["id"]


class WaterQualityDataSetViewset(MetaViewset):
    serializer_class = serializers.WaterQualityDataSetSerializer
    filterset_fields = set_filterset_fields_exclude(serializer_class)
    search_fields = filterset_fields + ["id"]


class DocumentViewset(MetaViewset):
    serializer_class = serializers.DocumentSerializer
    filterset_fields = set_filterset_fields_exclude(serializer_class)
    search_fields = filterset_fields + ["id"]


class PanelViewset(MetaViewset):
    serializer_class = serializers.PanelSerializer
    filterset_fields = set_filterset_fields_exclude(serializer_class)
    search_fields = filterset_fields + ["id"]
    renderer_classes = [
        DashboardRenderer,
        renderers.BrowsableAPIRenderer,
        renderers.JSONRenderer,
    ]
