import random
from django.shortcuts import render

blogs = [
    "As an IT student at Muni University, I'm discovering how technology can transform communities through code and innovation.",
    "Software installation and maintenance taught me precision and patience. Helping community members has been rewarding.",
    "Web development combines creativity with technical skills. Building websites shows how technology connects people."
]

# Using local images from your parent folder
images = [
    "/static/images/image1.png",
    "/static/images/image2.png", 
    "/static/images/image3.png"
]

def home(request):
    return render(request, 'blog/home.html')

def blog(request):
    random_blog = random.choice(blogs)
    random_image = random.choice(images)
    
    context = {
        'blog': random_blog,
        'image': random_image,
    }
    return render(request, 'blog/blog.html', context)

def show_all(request):
    context = {
        'all_blogs': zip(blogs, images),
    }
    return render(request, 'blog/show_all.html', context)

def about(request):
    return render(request, 'blog/about.html')