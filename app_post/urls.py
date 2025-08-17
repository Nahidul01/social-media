from django.urls import path 
from . import views
app_name = 'app_post'
urlpatterns = [
    path('', views.home, name='home'),
    path('liked/<pk>/', views.liked, name='liked'),
    path('unliked/<pk>/', views.unliked, name='unliked'),
    # path('post/<int:pk>/comment/', views.add_comment, name='add_comment')
    # path('post/<int:pk>/comment/', views.add_comment, name='add_comment'),
    path('post/<int:pk>/comment/', views.add_comment, name='add_comment'),

    path("share/<int:pk>/", views.share_post, name="share"),
    path('delete/<int:pk>/', views.delete_post, name='delete_post'),

]
