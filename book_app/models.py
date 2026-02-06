from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    phone = models.CharField(max_length=20)

    is_verified = models.BooleanField(default=False)

class UserOtp(models.Model):

    owner = models.ForeignKey(User,on_delete=models.CASCADE)

    otp = models.CharField(max_length=12,null=True)

    created_at = models.DateTimeField(auto_now_add=True)  

class Book(models.Model):

    title = models.CharField(max_length=200)

    author = models.CharField(max_length=200)

    cover_image = models.ImageField(upload_to='book_covers',null=True)

    genre = models.CharField(max_length=200,null=True)

    READING_STATUS = (
        ('WANT_TO_READ','Want to Read'),
        ('READING','Currently Reading'),
        ('READ','Finished Reading')
    )

    status = models.CharField(max_length=100,choices=READING_STATUS,default='WANT_TO_READ')

    rating = models.FloatField()

    review = models.TextField()

    pdf_file = models.FileField(upload_to='pdf-files',null=True)

    owner = models.ForeignKey(User,on_delete=models.CASCADE,related_name='books_user')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        
        return self.title 

class UserProfile(models.Model):

    owner = models.OneToOneField(User,on_delete=models.CASCADE,related_name='profile')

    bio = models.TextField()

    dob = models.DateField()

    profile_pic = models.ImageField(upload_to='profile-images',null=True)
