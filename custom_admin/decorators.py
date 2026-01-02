from django.shortcuts import redirect
from home.models import Profile

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        profile = Profile.objects.get(user=request.user)
        if profile.role != 'admin':
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper
