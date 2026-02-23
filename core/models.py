from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.PositiveIntegerField(null=True, blank=True)
    place = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
    
class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='locations/')
    actual_location = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Post by {self.user.username} at {self.created_at.strftime('%Y-%m-%d')}"
    
    @property
    def is_solved(self):
        return self.guesses.filter(is_correct=True).exists()

    @property
    def winner(self):
        correct_guess = self.guesses.filter(is_correct=True).first()
        if correct_guess:
            return correct_guess.user
        return None
    
class Guess(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='guesses')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    guess_text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s guess on {self.post.id}"