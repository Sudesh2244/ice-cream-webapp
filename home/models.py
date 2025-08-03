from django.db import models
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    #date = models.DateTimeField(auto_now_add=True)  # Automatically set the date when the contact is created

    