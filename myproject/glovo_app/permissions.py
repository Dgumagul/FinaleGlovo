from rest_framework.permissions import BasePermission

class ChekRolePermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'client'

class ChekCourierPermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'courier'

class CreateStorePermission(BasePermission):
    def has_permission(self, request, view):
        return request.user.role =='courier'