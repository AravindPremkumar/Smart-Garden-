from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import redirect

def admin_required(view_func):
    """
    Decorator for views that checks that the user is logged in and is an admin.
    """
    def check_admin(user):
        return user.is_authenticated and user.role == 'admin'
    return user_passes_test(check_admin, login_url='login')(view_func)

def botanist_required(view_func):
    """
    Decorator for views that checks that the user is logged in and is a botanist (if we add that role).
    For now, checking for strict role usage.
    """
    def check_botanist(user):
        return user.is_authenticated and (user.role == 'botanist' or user.role == 'admin')
    return user_passes_test(check_botanist, login_url='login')(view_func)
