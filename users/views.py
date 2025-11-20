
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.contrib.auth import get_user_model

@login_required
def users_view(request):
    User = get_user_model()
    users = User.objects.all()
    return render(request, 'users.html', {'users': users})
