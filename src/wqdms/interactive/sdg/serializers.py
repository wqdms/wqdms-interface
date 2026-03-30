
from rest_framework import serializers
from .models import Account
class AccountSerializer(serializers.ModelSerializer):
    '''auto generated serializer'''

    class Meta:
        model = Account
        fields = '__all__'


