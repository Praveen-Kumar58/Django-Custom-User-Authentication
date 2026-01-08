from django.db import models
from django.contrib.auth.models import AbstractBaseUser,PermissionsMixin,BaseUserManager

class ManageCustomUser(BaseUserManager):
    def create_user(self,email,fname,lname,password=None):
        if not email:
            raise ValueError("Email is required")
        ne=self.normalize_email(email)
        CUO=self.model(email=ne,fname=fname,lname=lname)
        CUO.set_password(password)
        CUO.save()
        return CUO
    
    def create_superuser(self,email,fname,lname,password):
        CUO=self.create_user(email,fname,lname,password)
        CUO.is_staff=True
        CUO.is_superuser=True
        CUO.save()

class CustomUser(AbstractBaseUser,PermissionsMixin):
    email=models.EmailField(primary_key=True)
    fname=models.CharField()
    lname=models.CharField()
    profile_photo=models.ImageField(upload_to='profile')
    is_active=models.BooleanField(default=True)
    is_superuser=models.BooleanField(default=False)
    is_staff=models.BooleanField(default=False)
    objects=ManageCustomUser()
    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['fname','lname']
    






