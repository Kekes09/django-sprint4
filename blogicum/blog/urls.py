from django.urls import path

from .views import (
    CategoryPostsView,
    HomeView,
    PostCreateView,
    PostDetailView,
    PostEditView,
    ProfileView,
    add_comment,
    delete_comment,
    delete_post,
    edit_comment,
    edit_profile,
)


app_name = 'blog'

urlpatterns = [
    path('', HomeView.as_view(), name='index'),
    path(
        'category/<slug:category_slug>/',
        CategoryPostsView.as_view(),
        name='category_posts'
    ),
    path(
        'profile/<str:username>/edit/',
        edit_profile,
        name='edit_profile'
    ),
    path(
        'profile/<str:username>/',
        ProfileView.as_view(),
        name='profile'
    ),
    path(
        'posts/create/',
        PostCreateView.as_view(),
        name='create_post'
    ),
    path(
        'posts/<int:post_id>/edit/',
        PostEditView.as_view(),
        name='edit_post'
    ),
    path(
        'posts/<int:post_id>/delete/',
        delete_post,
        name='delete_post'
    ),
    path(
        'posts/<int:post_id>/comment/',
        add_comment,
        name='add_comment'
    ),
    path(
        'posts/<int:post_id>/edit_comment/<int:comment_id>/',
        edit_comment,
        name='edit_comment'
    ),
    path(
        'posts/<int:post_id>/delete_comment/<int:comment_id>/',
        delete_comment,
        name='delete_comment'
    ),
    path(
        'posts/<int:post_id>/',
        PostDetailView.as_view(),
        name='post_detail'
    ),
]
