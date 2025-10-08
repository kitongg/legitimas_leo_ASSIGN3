from django.contrib import path
from proj.urls import urlpatterns

urlpatterns = [
    path('', admin.site.urls),
]