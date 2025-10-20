from django.db import models
from django.utils import timezone
from django.conf import settings

# Create your models here.
class FriendRequest(models.Model):
    from_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Utiliser settings.AUTH_USER_MODEL
        on_delete=models.CASCADE,
        related_name='friend_requests_sent'
    )
    to_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Utiliser settings.AUTH_USER_MODEL
        on_delete=models.CASCADE,
        related_name='friend_requests_received'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    accepted = models.BooleanField(default=False)

    class Meta:
        unique_together = ('from_user', 'to_user')

    def __str__(self):
        return f"{self.from_user} -> {self.to_user}"

class Friendship(models.Model):
    user1 = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Utiliser settings.AUTH_USER_MODEL
        on_delete=models.CASCADE,
        related_name='friendship_user1'
    )
    user2 = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # Utiliser settings.AUTH_USER_MODEL
        on_delete=models.CASCADE,
        related_name='friendship_user2'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user1', 'user2')

    def __str__(self):
        return f"{self.user1} <-> {self.user2}"