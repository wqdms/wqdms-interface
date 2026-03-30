
from rest_framework import viewsets
from .models import TestModel
from .serializers import TestModelSerializer
class TestModelViewSet(viewsets.ModelViewSet):
    '''auto generated viewset'''

    serializer_class = TestModelSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = set_filterset_fields_exclude(serializer_class)
    search_fields = filterset_fields + ["id"]
    def get_queryset(self):
        return self.serializer_class.Meta.model.objects.all()

