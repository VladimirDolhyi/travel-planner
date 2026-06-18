from rest_framework import serializers
from .models import TravelProject, ProjectPlace
from .services import ArtInstituteService


class TravelProjectSerializer(serializers.ModelSerializer):
    completed = serializers.SerializerMethodField()

    class Meta:
        model = TravelProject
        fields = (
            "id",
            "name",
            "description",
            "start_date",
            "completed",
        )

    def get_completed(self, obj):
        return obj.completed


class TravelProjectCreateSerializer(serializers.ModelSerializer):
    places = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True
    )

    completed = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = TravelProject
        fields = (
            "id",
            "name",
            "description",
            "start_date",
            "places",
            "completed",
        )

    def validate_places(self, value):
        if not value:
            raise serializers.ValidationError(
                "Project must contain at least 1 place."
            )

        if len(value) > 10:
            raise serializers.ValidationError(
                "Maximum 10 places allowed."
            )

        if len(value) != len(set(value)):
            raise serializers.ValidationError(
                "Duplicate external_id in request."
            )

        return value

    def create(self, validated_data):
        places_ids = validated_data.pop("places")

        project = TravelProject.objects.create(**validated_data)

        for external_id in places_ids:

            # 1. проверка через API
            artwork = ArtInstituteService.get_artwork(external_id)

            if not artwork:
                raise serializers.ValidationError(
                    f"Artwork {external_id} does not exist"
                )

            # 2. защита от дублей в БД (на всякий случай)
            if ProjectPlace.objects.filter(
                project=project,
                external_id=external_id
            ).exists():
                continue

            ProjectPlace.objects.create(
                project=project,
                external_id=artwork["id"],
                title=artwork["title"]
            )

        return project

    def get_completed(self, obj):
        return obj.completed


class ProjectPlaceSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProjectPlace
        fields = (
            "id",
            "external_id",
            "title",
            "notes",
            "visited",
        )


class AddPlaceSerializer(serializers.Serializer):
    external_id = serializers.IntegerField()

    artwork = None

    def validate_external_id(self, value):
        project = self.context["project"]

        # max 10 places
        if project.places.count() >= 10:
            raise serializers.ValidationError(
                "Maximum 10 places allowed"
            )

        # duplicate check
        if project.places.filter(external_id=value).exists():
            raise serializers.ValidationError(
                "Place already exists in project"
            )

        # API validation
        artwork = ArtInstituteService.get_artwork(value)

        if not artwork:
            raise serializers.ValidationError(
                "Place does not exist in external API"
            )

        self.artwork = artwork
        return value

    def create(self, validated_data):
        project = self.context["project"]

        return ProjectPlace.objects.create(
            project=project,
            external_id=self.artwork["id"],
            title=self.artwork["title"]
        )


class UpdateProjectPlaceSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProjectPlace
        fields = (
            "notes",
            "visited",
        )
