from django.shortcuts import render
from rest_framework import status, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Course, Lesson
from .serializers import (
    CourseSerializer,
    LessonSerializer,
    LessonMoveSerializer,
)
from .permissions import IsCourseOwner
from django.db.models import Max

class CourseViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def list(self, request):
        queryset = Course.objects.all()

        # optional filter: ?is_active=true/false
        is_active = request.query_params.get("is_active")
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == "true")

        serializer = CourseSerializer(queryset, many=True)
        return Response(serializer.data)

    def retrieve(self, request, pk=None):
        try:
            course = Course.objects.get(pk=pk, deleted_at__isnull=True)
        except Course.DoesNotExist:
            return Response({"detail": "Course not found"}, status=404)

        serializer = CourseSerializer(course)
        return Response(serializer.data)

    def create(self, request):
        serializer = CourseSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=201)

    def update(self, request, pk=None):
        try:
            course = Course.objects.get(pk=pk, deleted_at__isnull=True)
        except Course.DoesNotExist:
            return Response({"detail": "Course not found"}, status=404)

        self.check_object_permissions(request, course)  # owner check

        serializer = CourseSerializer(course, data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def destroy(self, request, pk=None):
        try:
            course = Course.objects.get(pk=pk, deleted_at__isnull=True)
        except Course.DoesNotExist:
            return Response({"detail": "Course not found"}, status=404)

        self.check_object_permissions(request, course)
        course.delete()
        return Response(status=204)

    # --- Custom actions ---

    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated, IsCourseOwner])
    def activate(self, request, pk=None):
        course = Course.objects.get(pk=pk)
        if course.is_active:
            return Response({"detail": "Already active"}, status=400)
        course.is_active = True
        course.save()
        return Response(CourseSerializer(course).data)

    @action(detail=True, methods=["post"], permission_classes=[IsAuthenticated, IsCourseOwner])
    def deactivate(self, request, pk=None):
        course = Course.objects.get(pk=pk)
        if not course.is_active:
            return Response({"detail": "Already inactive"}, status=400)
        course.is_active = False
        course.save()
        return Response(CourseSerializer(course).data)

    @action(detail=True, methods=["get"])
    def lessons(self, request, pk=None):
        try:
            course = Course.objects.get(pk=pk, deleted_at__isnull=True)
        except Course.DoesNotExist:
            return Response({"detail": "Course not found"}, status=404)

        lessons = course.lessons.filter(deleted_at__isnull=True)
        serializer = LessonSerializer(lessons, many=True)
        return Response(serializer.data) 

class LessonViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]

    def create(self, request):
        course_id = request.data.get("course_id")
        try:
            course = Course.objects.get(id=course_id, deleted_at__isnull=True)
        except Course.DoesNotExist:
            return Response({"detail": "Course not found"}, status=404)

        # Only owner can create lesson
        self.check_object_permissions(request, course)

        # auto compute the order (make first: order = min(order)-1)
        min_order = course.lessons.filter(deleted_at__isnull=True).aggregate(
            Max("order")
        )["order__max"]

        next_order = (min_order or 0) + 1

        data = request.data.copy()
        data["course"] = course.id
        data["order"] = next_order
        data["indentation"] = 0

        serializer = LessonSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=201)

    @action(detail=True, methods=["put"])
    def move(self, request, pk=None):
        try:
            lesson = Lesson.objects.get(pk=pk, deleted_at__isnull=True)
        except Lesson.DoesNotExist:
            return Response({"detail": "Lesson not found"}, status=404)

        course = lesson.course
        self.check_object_permissions(request, lesson)

        serializer = LessonMoveSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        before_id = serializer.validated_data.get("before_lesson_id")

        if before_id:
            try:
                before_lesson = Lesson.objects.get(pk=before_id)
                new_order = before_lesson.order - 0.01
            except Lesson.DoesNotExist:
                return Response({"detail": "Before lesson not found"}, status=404)
        else:
            max_order = course.lessons.filter(deleted_at__isnull=True).aggregate(
                Max("order")
            )["order__max"]
            new_order = (max_order or 0) + 1

        lesson.order = new_order
        lesson.indentation = 1 if before_id else 0
        lesson.save()

        return Response({"new_order": new_order})

    def destroy(self, request, pk=None):
        try:
            lesson = Lesson.objects.get(pk=pk, deleted_at__isnull=True)
        except Lesson.DoesNotExist:
            return Response({"detail": "Lesson not found"}, status=404)

        self.check_object_permissions(request, lesson)
        lesson.delete()
        return Response(status=204)

    @action(detail=True, methods=["post"])
    def publish(self, request, pk=None):
        lesson = Lesson.objects.get(pk=pk)
        self.check_object_permissions(request, lesson)

        lesson.is_published = True
        lesson.save()
        return Response(LessonSerializer(lesson).data)

    @action(detail=True, methods=["post"])
    def unpublish(self, request, pk=None):
        lesson = Lesson.objects.get(pk=pk)
        self.check_object_permissions(request, lesson)

        lesson.is_published = False
        lesson.save()
        return Response(LessonSerializer(lesson).data)

        
        