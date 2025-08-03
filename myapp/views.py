from django.shortcuts import render
from .models import Post  # Import your Post model

def index(request):
    posts = Post.objects.all()  # Fetch all Post objects from the database
    context = {'posts': posts} # Put them in a dictionary
    return render(request, 'myapp/index.html', context)
