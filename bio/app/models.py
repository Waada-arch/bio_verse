
# Create your models here.
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models

class CustomUser(AbstractUser):
    ROLES = (
        ('SCIENTIST', 'Scientist'),
        ('GOVERNANCE', 'Governance Member'),
        ('PLAYER', 'Gamification Player'),
    )
    role = models.CharField(max_length=20, choices=ROLES, default='PLAYER')
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True)

class Ecosystem(models.Model):
    name = models.CharField(max_length=100)
    dna_sequence = models.TextField()
    complexity = models.IntegerField(default=1)
    created_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class GovernanceProposal(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    votes = models.IntegerField(default=0)
    status = models.CharField(max_length=20, default='PENDING')


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Users must have an email address')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

