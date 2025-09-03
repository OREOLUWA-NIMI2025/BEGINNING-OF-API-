from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import post_save
# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    bio = models.CharField(max_length=100, blank=True, null=True)
    location = models.CharField(max_length = 30, blank=True, null=True)

    def __str__(self):
        return self.user.username
    

@receiver(post_save, sender=User)
def Create_user(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance,**kwargs):
    instance.profile.save()


# 
# class Profile(models.Model):
    # user = models.OneToOneField(User, on_delete=models.CASCADE)
    # bio = models.CharField(max_length=50, blank=True, null=True)
    # location = models.CharField(max_length=30, blank=True, null=True)
# 
    # def __str__(self):
        # return self.user.username
    # 
# 
# @receiver(post_save, sender=User)    # a decorator use to receive a signal from a models
# def Create_Profile(sender, instance, created, **kwargs):
    # if created:
        # Profile.objects.create(user=instance)
# 
# 
# @receiver(post_save, sender=User)
# def Save_user_profile(sender, instance, **kwargs):
    # instance.profile.save()