from django.urls import path, include
urlpatterns = []
urlpatterns += [path('sdg/', include('interactive.sdg.urls'))]