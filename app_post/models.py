from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='post')
    image = models.ImageField(upload_to='post_images')
    caption = models.TextField()
    upload_date = models.DateTimeField(auto_now_add=True, blank=True)
    update_date = models.DateTimeField(auto_now=True, blank=True)
    class Meta:
        ordering = ['-upload_date',]

class Likes(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='liked_post')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='liker')

    like_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return super().__str__()
    
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comment_post') 
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comment_user')
    comment_date = models.DateTimeField(auto_now_add=True)
    update_date = models.DateTimeField(auto_now=True)
    comment = models.TextField() 

    def __str__(self):
        return f'Comment by {self.user.username} on {self.post.id}'
