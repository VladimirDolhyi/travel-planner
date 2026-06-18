from django.urls import path
from .views import (
    TravelProjectViewSet,
    ProjectPlaceListCreateView,
    ProjectPlaceDetailView
)

project_list = TravelProjectViewSet.as_view({
    "get": "list",
    "post": "create"
})

project_detail = TravelProjectViewSet.as_view({
    "get": "retrieve",
    "patch": "partial_update",
    "delete": "destroy"
})

urlpatterns = [
    path(
        "projects/",
        project_list,
        name="project-list"
    ),

    path(
        "projects/<int:pk>/",
        project_detail,
        name="project-detail"
    ),
    path(
        "projects/<int:project_id>/places/",
        ProjectPlaceListCreateView.as_view(),
        name="project-places"
    ),

    path(
        "projects/<int:project_id>/places/<int:place_id>/",
        ProjectPlaceDetailView.as_view(),
        name="project-place-detail"
    ),
]
