from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.CharField(max_length=300, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    cover_image = models.ImageField(upload_to='covers/', blank=True, null=True)
    theme = models.CharField(
        max_length=10,
        choices=[('light', 'Light'), ('dark', 'Dark'), ('system', 'System')],
        default='light'
    )

    def __str__(self):
        return f"{self.user.username}'s profile"


class NotificationPreference(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='notification_prefs')
    comments_on_posts = models.BooleanField(default=True)
    replies_to_comments = models.BooleanField(default=True)
    likes_on_posts = models.BooleanField(default=False)
    newsletter_updates = models.BooleanField(default=True)


@receiver(post_save, sender=User)
def create_or_update_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
        NotificationPreference.objects.create(user=instance)
    else:
        Profile.objects.get_or_create(user=instance)
        NotificationPreference.objects.get_or_create(user=instance)