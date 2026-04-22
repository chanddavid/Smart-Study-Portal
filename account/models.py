# from django.db import models
# from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
# from django.conf import settings
# from rest_framework.authtoken.models import Token
# import random
# import string
# from django.utils.translation import gettext_lazy as _

# # Create your models here.
   
# class CustomAccountManager(BaseUserManager):

#     def create_user(self, email, username, password=None, **other_fields):
#         email = self.normalize_email(email)
#         user  = self.model(email=email, username=username, **other_fields)
#         if password is None:
#             S = 10  # number of characters in the string.  
#             # call random.choices() string module to find the string in Uppercase + numeric data.  
#             password=''.join(random.choices(string.ascii_uppercase + string.digits, k = S))
#         user.set_password(password)
#         user.save()
#         Token.objects.get_or_create(user=user)
#         return user
    
#     def create_superuser(self, email, username, password, **other_fields):
#         other_fields.setdefault('is_staff', True)
#         other_fields.setdefault('is_superuser', True)
#         other_fields.setdefault('is_active', True)

#         if other_fields.get('is_staff') is False:
#             raise ValueError('Superuser must be assigned is_staff = True')

#         if other_fields.get('is_superuser') is False:
#             raise ValueError('Superuser must be assigned is_superuser = True')
       
#         return self.create_user(email=email, username=username, password=password, **other_fields)
        


# def location(instance,filename):
#     return f'profile/{instance.name}/{instance.username}/{filename}'

# staff_role =(
#     ('Admin','Admin'),
#     ('Teacher','Teacher'),
#     ('Student','Student')
# )
    
# class Users(AbstractBaseUser, PermissionsMixin):
#     profile_pic     = models.ImageField(verbose_name='Profile Image',default='profile/default_user.png', upload_to=location,blank=True)
#     email           = models.EmailField(verbose_name='Email', unique=True)
#     username        = models.CharField(verbose_name='Username',max_length=255)
#     name            = models.CharField(verbose_name='Full Name',max_length=255)
#     ph_no           = models.CharField(verbose_name='Phone Number',max_length=20,unique=True)
#     addeess         = models.CharField(verbose_name='Address',max_length=255,blank=True,null=True)
#     is_active       = models.BooleanField(verbose_name='Active',default=False)
#     is_staff        = models.BooleanField(verbose_name='Staff',default=False)
#     is_supervisor   = models.BooleanField(verbose_name='Supervisor',default=False)
#     is_superuser    = models.BooleanField(verbose_name='Superuser',default=False)

#     user_role       = models.CharField(choices=staff_role,max_length=255,blank=True,null=True)

#     date_joined     = models.DateField(verbose_name='date joined',auto_now_add=True,auto_now=False)
#     current_status  = models.CharField(verbose_name="Current Status",max_length=50,choices=(('Online','Online'),('Offline','Offline')),default='Offline')

#     USERNAME_FIELD = 'email'
#     REQUIRED_FIELDS = ['username','ph_no']

#     objects = CustomAccountManager()

#     def __str__(self):
#         return f'{self.email}'

    
    
#     class Meta:
#         db_table='users'
#         verbose_name = _('User')
#         verbose_name_plural = _('Users')

