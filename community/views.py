from rest_framework.permissions import SAFE_METHODS, BasePermission, IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from .models import Comment, Post
from .serializers import CommentSerializer, PostSerializer


class IsAuthorOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        return (
            request.method in SAFE_METHODS
            or obj.author == request.user
            or request.user.is_staff
        )

class IsVerifiedArtistToCreate(BasePermission):
    def has_permission(self, request, view):
        if view.action != "create":
            return True
        return request.user.is_staff or request.user.is_verified_artist

class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.select_related("author")
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsAuthorOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

class PostViewSet(CommentViewSet):
    queryset = Post.objects.select_related("author").prefetch_related(
        "comments__author"
    )
    serializer_class = PostSerializer
    permission_classes = [
        IsAuthenticated, IsVerifiedArtistToCreate, IsAuthorOrReadOnly
    ]