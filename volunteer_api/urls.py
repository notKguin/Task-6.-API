from django.contrib import admin
from django.urls import path, include
from rest_framework import routers

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from core.views import (
    OrganizationViewSet,
    VolunteerViewSet,
    EventViewSet,
    ParticipationViewSet,
    AnnouncementViewSet,
    RegisterView,
)

router = routers.DefaultRouter()
router.register(r"organizations", OrganizationViewSet, basename="organization")
router.register(r"volunteers", VolunteerViewSet, basename="volunteer")
router.register(r"events", EventViewSet, basename="event")
router.register(r"participations", ParticipationViewSet, basename="participation")
router.register(r"announcements", AnnouncementViewSet, basename="announcement")

urlpatterns = [
    path("admin/", admin.site.urls),

    # Auth
    path("api/auth/register/", RegisterView.as_view(), name="register"),
    path("api/auth/", include("core.auth_urls")),

    # API
    path("api/", include(router.urls)),

    # OpenAPI / Swagger
    path("api/schema/", SpectacularAPIView.as_view(permission_classes=[]), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema", permission_classes=[]), name="swagger-ui"),
]
