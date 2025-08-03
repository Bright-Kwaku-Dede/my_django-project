from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Post  # 1. Import your Post model

# 2. Register your model here.
admin.site.register(Post)