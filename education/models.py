from django.db import models
from django.contrib.auth.models import User
from .base import SoftDeleteModel, ActiveManager
from decimal import Decimal

class Course(SoftDeleteModel):
    title=models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="owned_courses"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    object = ActiveManager()
    all_objects = models.Manager()

    def __str__(self):
        return self.title
    
class Lesson(SoftDeleteModel):
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="lessons"
    )
    title = models.CharField(max_length=255)
    content = models.TextField()
    order = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("0.00"))
    indentation = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    object = ActiveManager()
    all_objects = models.Manager()

    def __str__(self):
        return self.title