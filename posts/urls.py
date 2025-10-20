from django.urls import path
from .views import PostListView, PostDetailView
from . import views

urlpatterns = [
    path('', PostListView.as_view(), name='home'),
    path('post/new/', views.create_post, name='post-create'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('post/<int:pk>/like/', views.like_post, name='post-like'),
    path('post/<int:pk>/comment/', views.add_comment_to_post, name='add-comment-to-post'),
]