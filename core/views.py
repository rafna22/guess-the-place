from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Post, Profile, Guess
from .forms import UserRegistrationForm, UserUpdateForm, ProfileUpdateForm, PostForm, GuessForm
from django.contrib import messages

# Create your views here.
def signup_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            Profile.objects.create(user=user)
            
            login(request, user)
            return redirect('home')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'core/signup.html', {'form': form})

@login_required
def profile_view(request):
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, instance=request.user.profile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('profile') 
    else:
        
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form
    }
    return render(request, 'core/profile.html', context)

@login_required
def upload_view(request):
    if request.method == 'POST':
       
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user 
            post.save()
            return redirect('home')
    else:
        form = PostForm()
        
    return render(request, 'core/upload.html', {'form': form})

@login_required
def home_view(request):
    posts = Post.objects.all().order_by('-created_at')
    
    if request.method == 'POST':
        post_id = request.POST.get('post_id')
        post = get_object_or_404(Post, id=post_id)
        
        guess_form = GuessForm(request.POST)
        if guess_form.is_valid():

            if post.user == request.user:
                messages.error(request, "You cannot guess your own post!")
                return redirect('home')
            
            if post.is_solved:
                messages.error(request, "Too late! This place has already been guessed.")
                return redirect('home')
            
            guess = guess_form.save(commit=False)
            guess.user = request.user
            guess.post = post
            
            #victory condition
            
            # 1. Extract the raw strings
            raw_guess = guess.guess_text
            secret_answer = post.actual_location
            
            # 2. Clean the strings (remove edge spaces and make lowercase)
            cleaned_guess = raw_guess.strip().lower()
            cleaned_answer = secret_answer.strip().lower()
            
            # 3. Compare and assign victory
            if cleaned_guess == cleaned_answer:
                guess.is_correct = True
            else:
                guess.is_correct = False
                
            # Save the guess to the database
            guess.save()
            return redirect('home')
            
    else:
        guess_form = GuessForm()

    context = {
        'posts': posts,
        'guess_form': guess_form
    }
    return render(request, 'core/home.html', context)

@login_required
def delete_post_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    
    if post.user == request.user:
        post.delete()
        messages.success(request, "Post deleted successfully.")
    else:
        messages.error(request, "You can only delete your own posts.")
        
    return redirect('home')