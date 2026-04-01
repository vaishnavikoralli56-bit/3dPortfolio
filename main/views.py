from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import ContactMessage, Project


def index(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been saved. I will contact you soon.')
            return redirect('index')
    else:
        form = ContactForm()

    projects = list(Project.objects.all())
    if not projects:
        default_projects = [
            {
                'title': 'Interactive Portfolio Showcase',
                'description': 'This project highlights a polished personal portfolio with animated 3D visuals, responsive layout, and custom styling designed to impress clients and employers.',
                'video_file': 'project-1.mp4',
            },
            {
                'title': 'Modern UI Experience',
                'description': 'A clean interface demo that focuses on smooth transitions, accessible navigation, and a strong visual identity for user-friendly browsing.',
                'video_file': 'project-2.mp4',
            },
            {
                'title': 'Responsive Web Design',
                'description': 'Demonstrates adaptive layouts for multiple screen sizes, ensuring content remains readable and engaging on desktop, tablet, and mobile devices.',
                'video_file': 'project-3.mp4',
            },
            {
                'title': 'Creative Motion Graphics',
                'description': 'Features animated visual elements and modern UI components to convey professionalism, creativity, and strong brand presence.',
                'video_file': 'project-4.mp4',
            },
        ]
        for item in default_projects:
            Project.objects.get_or_create(
                video_file=item['video_file'],
                defaults={
                    'title': item['title'],
                    'description': item['description'],
                },
            )
        projects = list(Project.objects.all())

    contact_messages = ContactMessage.objects.order_by('-created_at')[:20]
    return render(request, 'main/index.html', {
        'projects': projects,
        'contact_form': form,
        'contact_messages': contact_messages,
    })
