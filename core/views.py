from django.contrib.auth.models import User
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema, OpenApiResponse

from .models import Organization, Volunteer, Event, Participation, Announcement
from .serializers import (
    OrganizationSerializer,
    VolunteerSerializer,
    EventSerializer,
    ParticipationSerializer,
    AnnouncementSerializer,
    RegisterSerializer,
)

class OrganizationViewSet(viewsets.ModelViewSet):
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer
    permission_classes = [IsAuthenticated]

class VolunteerViewSet(viewsets.ModelViewSet):
    queryset = Volunteer.objects.select_related("user", "organization").all()
    serializer_class = VolunteerSerializer
    permission_classes = [IsAuthenticated]

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.select_related("organization", "created_by").all()
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class ParticipationViewSet(viewsets.ModelViewSet):
    queryset = Participation.objects.select_related("event", "volunteer", "volunteer__user").all()
    serializer_class = ParticipationSerializer
    permission_classes = [IsAuthenticated]

class AnnouncementViewSet(viewsets.ModelViewSet):
    queryset = Announcement.objects.select_related("organization").all()
    serializer_class = AnnouncementSerializer
    permission_classes = [IsAuthenticated]

class RegisterView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        request=RegisterSerializer,
        responses={
            201: OpenApiResponse(
                description="Пользователь и профиль волонтёра созданы. Возвращаются JWT токены.",
                response=None
            ),
            400: OpenApiResponse(description="Ошибка валидации"),
        },
    )
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        refresh = RefreshToken.for_user(user)
        return Response(
            {
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                },
                "tokens": {
                    "refresh": str(refresh),
                    "access": str(refresh.access_token),
                },
            },
            status=status.HTTP_201_CREATED,
        )
