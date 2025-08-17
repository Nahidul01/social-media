from django.shortcuts import render, HttpResponseRedirect, redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from app_login.models import UserProfile, Follow
from django.views.decorators.http import require_GET
from .models import Post, Likes, Comment
from .forms import CommentForm
from django.http import JsonResponse
# Create your views here.

@login_required
def home(request):
    following_list = Follow.objects.filter(follower=request.user)
    posts = Post.objects.filter(author__in=following_list.values_list('following'))
    posts = Post.objects.all().order_by('-upload_date')
    # posts = Post.objects.filter(author__in=following_list.values_list('following')).order_by('-upload_date')

    # posts = Post.objects.all().order_by('-upload_date')
    liked_post = Likes.objects.filter(user=request.user)
    liked_post_list = liked_post.values_list('post',flat=True)
    print(liked_post_list)
    if request.method == "GET":
        search = request.GET.get('search', '')
        result = User.objects.filter(username__icontains=search) if search else []

    comment_form = CommentForm()
    return render(request, 'app_post/home.html', {'search':search, 'result': result, 'posts':posts, 'liked_post_list':liked_post_list, 'comment_form':comment_form})
# @login_required
# def home(request):
#     following_list = Follow.objects.filter(follower=request.user)
#     posts = Post.objects.filter(author__in=following_list.values_list('following')).order_by('-upload_date')
#     liked_post = Likes.objects.filter(user=request.user)
#     liked_post_list = liked_post.values_list('post', flat=True)
    
#     if request.method == "GET":
#         search = request.GET.get('search', '')
#         result = User.objects.filter(username__icontains=search) if search else []
    
#     comment_form = CommentForm()

#     return render(request, 'app_post/home.html', {
#         'search': search,
#         'result': result,
#         'posts': posts,
#         'liked_post_list': liked_post_list,
#         'comment_form': comment_form
#     })



# @login_required
# def liked(request, pk):
#     post = Post.objects.get(pk=pk)
#     already_liked = Likes.objects.filter(post=post, user=request.user)
#     if not already_liked:
#         liked_post = Likes(post=post, user=request.user)
#         liked_post.save()
#         print(liked_post)
#     # return HttpResponseRedirect(reverse('home'))
#     return 
# @login_required
# def unliked(request, pk):
#     post = Post.objects.get(pk=pk)
#     already_liked = Likes.objects.filter(post=post, user=request.user)
#     print(already_liked)
#     already_liked.delete()
#     return HttpResponseRedirect(reverse('home'))


@login_required
def liked(request, pk):
    post = Post.objects.get(pk=pk)
    like, created = Likes.objects.get_or_create(post=post, user=request.user)
    likes_count = Likes.objects.filter(post=post).count()
    return JsonResponse({'status': 'liked', 'likes_count': likes_count})

@login_required
def unliked(request, pk):
    post = Post.objects.get(pk=pk)
    Likes.objects.filter(post=post, user=request.user).delete()
    likes_count = Likes.objects.filter(post=post).count()
    return JsonResponse({'status': 'unliked', 'likes_count': likes_count})

# def comments(request, pk):
#     post = get_object_or_404(Post, pk=pk)
#     commnet_form = Comment
#     if request.method == 'POST':
#         commnet_form = Comment(request.POST)
#         if commnet_form.is_valid():
#             comment = commnet_form.save(commit=False)
#             comment.user = request.user
#             comment.post = post
#             comment.save()
#             return HttpResponseRedirect(reverse('app_post:home', kwargs={'pk':pk}))
    
#     return render(request, 'app_post/home.html', {'comment_form':commnet_form})

@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        comment_form = CommentForm(request.POST)

        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.user = request.user
            comment.post = post
            comment.save()
            return redirect('app_post:home')  # or to the post detail page if you have one
    else:
        comment_form = CommentForm()
    
    return render(request, 'app_post/home.html', {'comment_form': comment_form})


@login_required
def share_post(request, pk):
    original_post = get_object_or_404(Post, pk=pk)

    # Example: create a new post as "shared"
    Post.objects.create(
        author=request.user,
        image=original_post.image,
        caption=f"Shared from {original_post.author.username}: {original_post.caption}"
    )

    return redirect("app_post:home")  # make sure "dashboard" exists in urls.py


@login_required
def delete_post(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if post.author != request.user:
        return JsonResponse({'status': 'forbidden'}, status=403)

    post.delete()
    # Always return JSON
    return JsonResponse({'status': 'deleted', 'post_id': pk})