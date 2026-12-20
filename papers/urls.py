from django.urls import re_path
from django.views.generic import ListView, DetailView
from papers.models import Post

urlpatterns = [
                re_path(r'^$', ListView.as_view(
                                    queryset=Post.objects.all()[:25],
                                    template_name="papers/blog.html")),

                re_path(r'^(?P<pk>\d+)$', DetailView.as_view(
                                    model = Post,
                                    template_name="papers/post.html")),

            ]
