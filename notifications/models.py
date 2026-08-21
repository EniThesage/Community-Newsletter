from django.db import models
from django.contrib.auth.models import User
from newsletter.models import Post

# Create your models here.
class Notification(models.Model):
    VERB_CHOICES = [
        ('like', 'liked your newsletter'),
        ('comment', 'commented on your post'),
        ('reply', 'replied to your comment'),
        ('featured', 'Your newsletter was featured on the homepage'),
    ]

    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    actor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='+', null=True, blank=True)
    verb = models.CharField(max_length=20, choices=VERB_CHOICES)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, null=True, blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Notification for {self.recipient.username}: {self.verb}"

    @property
    def message(self):
        if self.verb == 'featured':
            return self.get_verb_display()
        actor_name = self.actor.get_full_name() if self.actor else 'Someone'
        if self.post:
            return f'{actor_name} {self.get_verb_display()} "{self.post.title}"'
        return f'{actor_name} {self.get_verb_display()}'