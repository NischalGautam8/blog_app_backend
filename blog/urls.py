from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.list_blogs),
    path('posts/create/', views.create_blog),
    path("posts/<int:blog_id>/", views.get_blog_by_id),
    path("posts/<int:blog_id>/update/", views.update_blog),
    path("posts/<int:blog_id>/delete/", views.delete_blog),
    path('register/', views.signup),
    path('login/', views.login_view),
]
