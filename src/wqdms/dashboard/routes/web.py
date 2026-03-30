from rest_framework import routers
from wqdms.dashboard import views

router = routers.SimpleRouter()
router.register(r"", views.PanelViewset, basename="panel")

urlpatterns = router.urls
