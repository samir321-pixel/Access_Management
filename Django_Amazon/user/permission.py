from rest_framework.permissions import BasePermission


class IsOwner(BasePermission):
    message = "Only owners can access this API."

    def has_permission(self, request, view):
        if request.user.is_authenticated:
            if request.user.is_superuser:
                return True
        return False


class IsOwnerOrFullAccess(BasePermission):
    message = "Only owners can access this API."

    def has_permission(self, request, view):
        if request.user.is_authenticated:
            if request.user.is_superuser:
                return True
        return False
