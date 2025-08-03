from django.db import models

# Create your models here.
from django.db import models

class Post(models.Model):
    """
    A model to represent a blog post.
    """
    title = models.CharField(max_length=200)
    content = models.TextField()
    pub_date = models.DateTimeField('date published')

    def __str__(self):
        return self.title