
from django.shortcuts import render


def home(request):

    skills = [
        'Python',
        'Django',
        'HTML',
        'CSS',
        'Tkinter',
        'Git',
        'GitHub',
        'SQL',
    ]

    projects = [
        {
            'title': 'City Jam Website',
            'description': 'A responsive landing page designed for PC and smartphone screens.',
            'technology': 'HTML, CSS',
            'status': 'Completed',
            'github': 'https://github.com/yunik527/city-jam-project',
        },
        {
            'title': 'Barbershop Website',
            'description': 'A website featuring barber services, pricing, gallery and contact pages.',
            'technology': 'HTML, CSS',
            'status': 'Completed',
            'github': 'https://github.com/yunik527/Barber-shop-website',
        },
        {
            'title': 'Calculator Application',
            'description': 'A basic desktop calculator application created with Python.',
            'technology': 'Python, Tkinter',
            'status': 'Completed',
            'github': '',
        },
        {
            'title': 'BMI Calculator',
            'description': 'A desktop application that calculates Body Mass Index.',
            'technology': 'Python, Tkinter',
            'status': 'Completed',
            'github': '',
        },
        {
            'title': 'Age Calculator',
            'description': 'A desktop application that calculates age.',
            'technology': 'Python, Tkinter',
            'status': 'Completed',
            'github': '',
        },
        {
            'title': 'YUNIK Portfolio',
            'description': 'My personal developer portfolio built using Django.',
            'technology': 'Python, Django, HTML, CSS',
            'status': 'In Progress',
            'github': '',
        },
    ]

    context = {
        'name': 'Yunik Thapa',
        'role': 'Aspiring Backend Developer',
        'location': 'Osaka, Japan',
        'email': 'uniquethapakazi@gmail.com',
        'skills': skills,
        'projects': projects,
    }

    return render(request, 'portfolio/home.html', context)
