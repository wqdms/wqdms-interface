
from rest_framework import viewsets, permissions
from dashboard.views import set_filterset_fields_exclude
from .models import Account
from .serializers import AccountSerializer
class AccountViewSet(viewsets.ModelViewSet):
    '''auto generated viewset'''

    serializer_class = AccountSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = set_filterset_fields_exclude(serializer_class)
    search_fields = filterset_fields + ["id"]
    def get_queryset(self):
        return self.serializer_class.Meta.model.objects.all()

