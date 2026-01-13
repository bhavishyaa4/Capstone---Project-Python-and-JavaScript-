from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import models

class Match(models.Model):
    SPORT_CHOICES = [
        ("Football", "Football"),
        ("Basketball", "Basketball"),
        ("Cricket", "Cricket"),
        ("Other", "Other")
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    sport = models.CharField(max_length=20, choices=SPORT_CHOICES)
    custom_sport = models.CharField(max_length=50, blank=True)
    team_a = models.CharField(max_length=50)
    team_b = models.CharField(max_length=50)

    score_a_text = models.CharField(max_length=20, blank=True, null=True)
    score_b_text = models.CharField(max_length=20, blank=True, null=True)

    match_date = models.DateField()

    def __str__(self):
        return f"{self.team_a} vs {self.team_b} ({self.sport})"
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_picture = models.ImageField(upload_to="profile_pics/", blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
    
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()