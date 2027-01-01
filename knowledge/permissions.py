from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsArtistOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        user = request.user
        if request.method == "DELETE":
            return user.is_staff
        return user.is_authenticated and (
            user.is_staff or user.role == "tattoo_artist"
        )