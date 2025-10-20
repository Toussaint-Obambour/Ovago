from django.db import models
from django.utils import timezone
from django.conf import settings
# Create your models here.

class Post(models.Model):
    content = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Utiliser settings.AUTH_USER_MODEL
        on_delete=models.CASCADE,
        related_name='posts'
    )
    date_posted = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='post_images/', blank=True, null=True)
    likes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,  # Utiliser settings.AUTH_USER_MODEL
        related_name='liked_posts',
        blank=True
    )

    def __str__(self):
        return self.content[:50]

    @property
    def total_likes(self):
        return self.likes.count

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Utiliser settings.AUTH_USER_MODEL
        on_delete=models.CASCADE,
        related_name='comments'
    )
    content = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,  # Utiliser settings.AUTH_USER_MODEL
        related_name='liked_comments',
        blank=True
    )

    def __str__(self):
        return self.content[:50]