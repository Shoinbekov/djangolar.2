from rest_framework.permissions import BasePermission

class IsCourseOwner(BasePermission):
    """
    Allows access only to the owner of the course.
    """

    def has_object_permission(self, request, view, obj):
        if hasattr(obj, "course"):
            return obj.course.owner == request.user
        
        return obj.owner == request.user