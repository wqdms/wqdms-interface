
from django.db import models
class Account(models.Model):
    '''auto generated model'''

    class Meta:
        app_label = 'interactive'

    name = models.TextField(blank=True, null=True)

