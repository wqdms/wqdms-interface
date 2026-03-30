
from rest_framework import serializers
from .models import TestModel
class TestModelSerializer(serializers.ModelSerializer):
    '''auto generated serializer'''

    class Meta:
        model = TestModel
        fields = '__all__'


