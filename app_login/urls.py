from django.urls import path, include
from . import views

app_name = 'app_login'
urlpatterns = [
    path('signup/', views.sign_up, name='signup'),
    path("login/", views.login_page, name="login_page"),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout_user, name='logout_user'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
    path('user/<username>/', views.user, name='user'),
    path('follow/<username>/', views.follow, name='follow'),
    path('unfollo/<username>/', views.unfollow, name='unfollow'),
]
