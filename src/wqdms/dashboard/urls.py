from rest_framework import routers
from wqdms.dashboard import views

router = routers.DefaultRouter()

router.register(r"report", views.ReportViewset, basename="report")
router.register(r"category", views.ReportCategoryViewset, basename="report_category")
router.register(r"appendix", views.AppendixViewset, basename="appendix")
router.register(r"appendix-file", views.AppendixFileViewset, basename="appendix_file")
router.register(r"datasets", views.WaterQualityDataSetViewset, basename="datasets")
router.register(r"document", views.DocumentViewset, basename="document")

urlpatterns = router.urls
