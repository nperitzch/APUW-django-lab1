from rest_framework.permissions import BasePermission



ACCESS_RULES = {
    "anonymous": {
        "movies": {"GET"}
    },
    "user": {
        "movies": {"GET"}
    },
    "admin": {
        "movies": {"GET", "POST", "PUT", "PATCH", "DELETE"}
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
