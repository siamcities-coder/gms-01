from django.conf.urls.i18n import i18n_patterns
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
]

urlpatterns += i18n_patterns(
    path('dashboard/', include('dashboard.urls')),
    path('users/', include('users.urls')),
    path('logout/', include('django.contrib.auth.urls')),
    prefix_default_language=True,
)
