
from rest_framework import routers
from .views import TestModelViewSet
router = routers.DefaultRouter()
router.register(r'testmodel', TestModelViewSet, basename='testmodel')
urlpatterns = [
    path("interactive/", include(router.urls)),
]
