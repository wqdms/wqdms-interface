from rest_framework import serializers
from wqdms.dashboard.db import models


class MetaModelSerializer(serializers.ModelSerializer):
    has_owner = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = None

    def get_has_owner(self, instance):
        return instance.has_owner.username

    def create(self, validated_data):
        validated_data["has_owner"] = self.context["request"].user
        return super().create(validated_data)


class ReportCategorySerializer(MetaModelSerializer):
    class Meta:
        model = models.ReportCategory
        fields = "__all__"


class AppendixSerializer(MetaModelSerializer):
    class Meta:
        model = models.Appendix
        fields = [
            "name",
            "label",
            "has_owner",
            "has_members",
            "file",
            "tag",
            "namespace",
            "uri",
            "api",
            "wiki",
            "meta",
            "description",
        ]


class AppendixFileSerializer(MetaModelSerializer):
    file = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = models.Appendix
        fields = ["name", "label", "has_owner", "has_members", "file", "content"]
        read_only_fields = [
            "name",
            "label",
            "has_owner",
            "has_members",
            "file",
            "content",
        ]

    def get_file(self, instance):
        return instance.file.url


class ReportSerializer(MetaModelSerializer):
    class Meta:
        model = models.Report
        fields = "__all__"


class WaterQualityDataSetSerializer(MetaModelSerializer):
    class Meta:
        model = models.WaterQualityDataSet
        fields = "__all__"


class DocumentSerializer(MetaModelSerializer):
    class Meta:
        model = models.Document
        fields = "__all__"


class PanelSerializer(MetaModelSerializer):
    class Meta:
        model = models.Panel
        fields = "__all__"
