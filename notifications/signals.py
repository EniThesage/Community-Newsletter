from django.db.models.signals import post_save
from django.dispatch import receiver
from interactions.models import Like, Comment
from notifications.models import Notification

@receiver(post_save, sender=Like)
def create_like_notification(sender, instance, created, **kwargs):
    if created and instance.user != instance.post.author:
        prefs = getattr(instance.post.author, 'notification_prefs', None)
        if prefs and not prefs.likes_on_posts:
            return
        Notification.objects.create(
            recipient=instance.post.author, actor=instance.user, verb='like', post=instance.post,
        )

@receiver(post_save, sender=Comment)
def create_comment_notification(sender, instance, created, **kwargs):
    if not created:
        return

    if instance.parent:
        if instance.author != instance.parent.author:
            prefs = getattr(instance.parent.author, 'notification_prefs', None)
            if not prefs or prefs.replies_to_comments:
                Notification.objects.create(
                    recipient=instance.parent.author,
                    actor=instance.author,
                    verb='reply',
                    post=instance.post,
                )
    else:
        if instance.author != instance.post.author:
            prefs = getattr(instance.post.author, 'notification_prefs', None)
            if not prefs or prefs.comments_on_posts:
                Notification.objects.create(
                    recipient=instance.post.author,
                    actor=instance.author,
                    verb='comment',
                    post=instance.post,
                )