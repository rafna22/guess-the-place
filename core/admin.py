from django.contrib import admin
from .models import Profile, Post, Guess

admin.site.register(Profile)
admin.site.register(Post)
admin.site.register(Guess)

# Register your models here.
