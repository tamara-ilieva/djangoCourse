from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404

from .models import Post


def home(request):
    return HttpResponse("Hello from Django! \n This is changed now!!!")


def post_list(request):
    posts = Post.objects.all()
    return render(request, 'posts/post_list.html', {'lista': posts})


def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    return render(request, 'posts/post_detail.html', {'post': post})
