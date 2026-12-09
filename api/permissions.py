from rest_framework.permissions import BasePermission, SAFE_METHODS



ACCESS_RULES = {
    "anonymous": {
        "movies": {"GET"},
        "users": {"POST", "GET"}
    },
    "user": {
        "movies": {"GET"},
        "users": {"GET", "PUT", "PATCH", "DELETE"}
    },
    "admin": {
        "movies": {"GET", "POST", "PUT", "PATCH", "DELETE"},
        "users": {"GET", "POST", "PUT", "PATCH", "DELETE"}
    }
}


class RoleMethodPermission(BasePermission):
    def has_permission(self, request, view): # type: ignore
        user = request.user
        if not user.is_authenticated:
            role = "anonymous"
        elif user.is_staff:
            role = "admin"
        else:
            role = "user"
        
        allowed = ACCESS_RULES[role].get(view.resource_name, set())
        return request.method in allowed

class IsSelfOrAdmin(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        allowed = request.user.is_staff or obj == request.user
        return allowed