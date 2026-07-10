from django.db import models

# Create your models here.
class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    usertype=models.CharField(max_length=100)

class Author(models.Model):
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    firstname=models.CharField(max_length=100)
    lastname=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    dob=models.CharField(max_length=100)
    gender=models.CharField(max_length=100) 
    phno=models.CharField(max_length=100)
    image=models.CharField(max_length=2000)
    status=models.CharField(max_length=200)

class Category(models.Model):
    AUTHOR=models.ForeignKey(Author,on_delete=models.CASCADE)
    category=models.CharField(max_length=100)

class Content(models.Model):
    AUTHOR=models.ForeignKey(Author,on_delete=models.CASCADE)
    CATEGORY=models.ForeignKey(Category,on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    content=models.CharField(max_length=5000)
    published_date=models.CharField(max_length=100)
    photo=models.CharField(max_length=100)
    seo_title=models.CharField(max_length=100)
    description=models.CharField(max_length=1000)
    date=models.DateField(auto_now=True)
    
class Visitor(models.Model):
     LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
     firstname=models.CharField(max_length=100)
     lastname=models.CharField(max_length=100)
     email=models.CharField(max_length=100)
     dob=models.CharField(max_length=100)
     gender=models.CharField(max_length=100)
    
     phno=models.CharField(max_length=100)
     image=models.CharField(max_length=100,null=True,blank=True)


class Comment(models.Model):
     VISITOR=models.ForeignKey(Visitor,on_delete=models.CASCADE)
     CONTENT=models.ForeignKey(Content,on_delete=models.CASCADE)
     comment=models.CharField(max_length=100)
     date=models.CharField(max_length=100)
    






 