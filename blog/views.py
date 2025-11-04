# mypersonalblog/blog/views.py

from django.shortcuts import render
import random

# Global scope lists for blogs and images (as requested)
# Replace the image URLs with links to your own images once uploaded or hosted.
# For now, I'll use placeholders.
# You mentioned Image 1, Image 2, Image 3 - let's use those
# mypersonalblog/blog/views.py


images = [
    '/static/img/image1.jpg', 
    '/static/img/image2.jpg', 
    '/static/img/image3.jpg',
    '/static/img/image4.jpg',
    '/static/img/image5.jpg',

]

blogs = [
    "Hello there! Welcome to my personal blog. I'm excited to share my thoughts and projects with you. This is the first entry, chosen at random!",
    "This is a second blog entry. I'm learning Django and loving it! The process of building web applications is fascinating. Hope you enjoy the content.",
    "Here's a third post about my journey in programming. It's challenging but incredibly rewarding to see your code come to life. Stay tuned for more updates!",
    "A quick thought for today: Never stop learning. The tech world evolves so fast, and continuous learning is key to staying relevant and growing your skills.",
    "Reflecting on my bootcamp experience. It's intense, but the hands-on practice makes a huge difference. Highly recommend it to anyone looking to kickstart their dev career."
]


def blog_list(request):
    """
    View for the main page (/) and /blog.
    Displays one random blog and one random image.
    """
    random_blog = random.choice(blogs)
    random_image = random.choice(images)
    context = {
        'blog_entry': random_blog,
        'image_url': random_image,
    }
    return render(request, 'blog/blog.html', context)

def show_all(request):
    """
    View to display all blogs and images.
    """
    context = {
        'all_blogs': blogs,
        'all_images': images,
    }
    return render(request, 'blog/show_all.html', context)

def about(request):
    """
    View to display information about the creator.
    """
    return render(request, 'blog/about.html')