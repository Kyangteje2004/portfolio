from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def home(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your message has been sent successfully.')
            return redirect('home')
    else:
        form = ContactForm()
    
    context = {
        'form': form,
        'skills': [
            {'name': 'Python', 'level': 75, 'icon': '🐍'},
            {'name': 'Django', 'level': 60, 'icon': '🌿'},
            {'name': 'HTML/CSS', 'level': 70, 'icon': '🎨'},
            {'name': 'JavaScript', 'level': 50, 'icon': '⚡'},
            {'name': 'SQL', 'level': 55, 'icon': '🗄️'},
            {'name': 'Git', 'level': 60, 'icon': '🔧'},
        ],
        'certifications': [
            {
                'title': 'Python Skill Up',
                'issuer': 'GeeksforGeeks × NationSkillUp',
                'year': '2024',
                'description': 'Completed Python Skill Up course covering core Python programming concepts, data structures, and practical coding skills.',
                'badge': '🏆',
            },
            {
                'title': 'Python Fundamentals',
                'issuer': 'Online Course',
                'year': '2024',
                'description': 'Mastered Python fundamentals including variables, loops, functions, OOP, and file handling.',
                'badge': '🐍',
            },
            {
                'title': 'Django Basics & Web Development',
                'issuer': 'Web Development Tutorials',
                'year': '2024',
                'description': 'Learned Django framework fundamentals: models, views, templates, URL routing, and building dynamic web applications.',
                'badge': '🌐',
            },
        ],
    }
    return render(request, 'portfolio/home.html', context)
