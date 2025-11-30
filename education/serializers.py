from rest_framework import serializers
from .models import Course, Lesson

class CourseSerializer(serializers.ModelSerializer):
    owner = serializers.StringRelatedField(read_only=True)
    lessons_count = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            "id",
            "title",
            "description",
            "is_active",
            "owner",
            "lessons_count",
            "created_at",
            "updated_at",
            "deleted_at",
        ]
        read_only_fields = ["owner", "lessons_count", "deleted_at"]

    def get_lessons_count(self, obj):
        return obj.lessons.filter(deleted_at__isnull=True).count()

    def create(self, validated_data):
        validated_data["owner"] = self.context["request"].user
        return super().create(validated_data)
    
    def update(self, instance, validated_data):
        validated_data.pop("owner", None)
        return super().update(instance, validated_data)