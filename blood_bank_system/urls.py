"""Project URL configuration."""

from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('donors/', include('donors.urls')),
    path('lab/', include('lab.urls')),
    path('inventory/', include('inventory.urls')),
    path('patients/', include('patients.urls')),
    path('staff/', include('staff.urls')),
]

if not settings.DEBUG:
    # Serve project static assets in production environments where no separate static host is configured.
    urlpatterns += [
        re_path(
            r'^static/(?P<path>.*)$',
            serve,
            {'document_root': str(settings.STATICFILES_DIRS[0])},
        ),
    ]
