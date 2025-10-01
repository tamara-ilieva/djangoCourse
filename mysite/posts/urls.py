from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('posts/', views.post_list, name='post_list'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('post/<int:id>/edit/', views.edit_post, name='edit_post'),
    path('post/new/', views.create_post, name='create_post'),
    path('post/<int:id>/delete/', views.delete_post, name='delete_post'),
    path('comments/', views.list_comments, name="list_comments")

]
