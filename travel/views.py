from django.shortcuts import get_object_or_404

from rest_framework import viewsets, generics
from rest_framework.exceptions import ValidationError

from .models import TravelProject, ProjectPlace
from .serializers import (
    TravelProjectSerializer,
    TravelProjectCreateSerializer,
    ProjectPlaceSerializer,
    AddPlaceSerializer,
    UpdateProjectPlaceSerializer
)


class TravelProjectViewSet(viewsets.ModelViewSet):
    queryset = TravelProject.objects.all()

    def get_serializer_class(self):
        if self.action == "create":
            return TravelProjectCreateSerializer
        return TravelProjectSerializer

    def destroy(self, request, *args, **kwargs):
        project = self.get_object()

        if project.places.filter(visited=True).exists():
            raise ValidationError(
                "Cannot delete project with visited places."
            )

        return super().destroy(request, *args, **kwargs)


class ProjectPlaceListCreateView(generics.ListCreateAPIView):

    def get_queryset(self):
        return ProjectPlace.objects.filter(
            project_id=self.kwargs["project_id"]
        )

    def get_serializer_class(self):
        if self.request.method == "POST":
            return AddPlaceSerializer
        return ProjectPlaceSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()

        context["project"] = get_object_or_404(
            TravelProject, pk=self.kwargs["project_id"]
        )
        return context


class ProjectPlaceDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = ProjectPlaceSerializer

    def get_queryset(self):
        return ProjectPlace.objects.filter(
            project_id=self.kwargs["project_id"]
        )

    def get_serializer_class(self):
        if self.request.method in ["PATCH", "PUT"]:
            return UpdateProjectPlaceSerializer
        return ProjectPlaceSerializer

    lookup_url_kwarg = "place_id"
