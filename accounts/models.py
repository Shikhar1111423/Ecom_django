from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

class MyAccountManager(BaseUserManager): #handles django custon user model
    def create_user(self,first_name,last_name,username,email,phone,password=None): 
        if not email:
            raise ValueError('email address is required')
        if not username:
            raise ValueError('username is required')
        user = self.model(
            email = self.normalize_email(email),
            username = username,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
           
        )
        
        user.set_password(password) #hashes plain-text password and stores hash in object’s password field
        user.save(using=self._db) # writes account to database. before this the object exists only in memory. self._db is the database the manager is using, usually default, so save goes to same place the query would.
        return user
    
    def create_superuser(self,first_name,last_name,email,username,password,phone): #take all details from this method to create_user method then user gget created and set all permissions required for superadmin 
        user=self.create_user( 
            email = self.normalize_email(email),
            username = username,
            password = password,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
        )
        # we can find this directly in django documentation
        user.is_admin = True
        user.is_active=True
        user.is_staff = True
        user.is_superadmin = True
        user.save(using= self._db)
        
        return user
        
        
class Account(AbstractBaseUser):
    #required
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    username = models.CharField(max_length=50,unique=True)
    email = models.CharField(max_length=50,unique=True) 
    phone = models.CharField(max_length=50,unique=True)
    

    date_joined = models.DateTimeField(auto_now_add=True)  
    last_login = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    is_superadmin = models.BooleanField(default=False)
    
    USERNAME_FIELD = 'email' #tells Django email is login identifier.
    REQUIRED_FIELDS=['username','first_name','last_name']
    
    
    objects = MyAccountManager() #need to tell the account we are using myaccountmanager for all these operations for the Account 
    def __str__(self):
        return self.email # when we return account object inside template,it should return email in string form
    #if user is admin he has permission do all the changes
    def has_perm(self,perm,obj = None): #  if user is admin he has all permissions to make the changes
        return self.is_admin
    
    def has_module_perms(self, add_label):
        return True
    
    