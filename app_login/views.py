from django.shortcuts import render, HttpResponseRedirect
from django.contrib.auth import authenticate, login, logout
from .forms import CreateNewUser, EditProfile
from django.urls import reverse, reverse_lazy
from .models import UserProfile, Follow
from app_post.forms import PostForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404
# Create your views here.
def sign_up(request):
    registered = False
    if request.method == 'POST':
        form = CreateNewUser(request.POST)

        if form.is_valid():
            form.save()
            registered = True
            user_profile = UserProfile()

            return HttpResponseRedirect(reverse('app_login:login_page'))

    else:
        form = CreateNewUser()

    return render(request, 'app_login/sign_up.html', {'form':form})

def login_page(request):
    if request.method == 'POST':
        form = AuthenticationForm(data= request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return HttpResponseRedirect(reverse('app_post:home'))
    else:
        form = AuthenticationForm()
    return render(request, 'app_login/login.html', {'form':form})

@login_required
def edit_profile(request):
    current_user, create = UserProfile.objects.get_or_create(user=request.user)
    if request.method =="POST":
        form = EditProfile(request.POST, request.FILES, instance=current_user)
        if form.is_valid():
            form.save()
            form = EditProfile(instance=current_user)
            return HttpResponseRedirect(reverse('app_login:profile'))
    else:
        form = EditProfile(instance=current_user)

    return render(request, 'app_login/profile.html', {'form':form})

@login_required
def logout_user(request):
    logout(request)
    return HttpResponseRedirect(reverse('app_login:login_page'))

def profile(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return HttpResponseRedirect(reverse('app_post:home'))
    else:
        form = PostForm()
    return render(request, 'app_login/user.html', {'form':form})


@login_required
def user(request, username):
    user_other = User.objects.get(username=username)

    already_followed = Follow.objects.filter(follower=request.user, following=user_other)
    if user_other == request.user:
        return HttpResponseRedirect(reverse('app_login:profile'))
    return render(request, 'app_login/user_other.html', {'user_other':user_other, 'already_followed':already_followed})


@login_required
def follow(request, username):
    following_user = User.objects.get(username=username)
    follower_user = request.user
    already_follow = Follow.objects.filter(follower=follower_user, following=following_user)
    if not already_follow:
        # follower_user = Follow(follower=follower_user, following=following_user)
        Follow.objects.create(follower=follower_user, following=following_user)
    return HttpResponseRedirect(reverse('app_login:user', kwargs={'username':username}))

def unfollow(request, username):
    following_user = User.objects.get(username=username)
    follower_user = request.user
    already_follow = Follow.objects.filter(follower=follower_user, following=following_user)
    already_follow.delete()
    return HttpResponseRedirect(reverse('app_login:user', kwargs={'username':username}))