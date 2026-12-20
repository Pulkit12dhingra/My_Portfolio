from django.urls import re_path, include
from django.contrib import admin

urlpatterns = [
    re_path(r'^admin/', admin.site.urls),
    re_path(r'^', include('personal.urls')),
    re_path(r'^blog/', include('blog.urls')),
    re_path(r'^projects/', include('projects.urls')),
    re_path(r'^papers/', include('papers.urls')),
    
]