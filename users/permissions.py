from rest_framework.permissions import BasePermission


class IsModerator(BasePermission):
    """Разрешение только для пользователей из группы 'moderators'."""

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name='moderators').exists()
        )


class IsNotModerator(BasePermission):
    """Запрет для модераторов (разрешает всем остальным авторизованным)."""

    def has_permission(self, request, view):
        return not (
            request.user
            and request.user.is_authenticated
            and request.user.groups.filter(name='moderators').exists()
        )

class IsOwner(BasePermission):
    """Разрешение только для владельца объекта."""

    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user

class IsModeratorOrOwner(BasePermission):
    """Разрешает модератору — любой объект, обычному пользователю — только свой."""

    def has_object_permission(self, request, view, obj):
        if request.user.groups.filter(name='moderators').exists():
            return True
        return obj.owner == request.user

class IsSelf(BasePermission):
    """Разрешение только для владельца собственного профиля."""

    def has_object_permission(self, request, view, obj):
        return obj == request.user
