from django.shortcuts import render


def index(request):
    context = {
        "blog_title": "Backend Notes",
        "description": "Учебный блог о программировании, Python и разработке.",
        "posts_count": 3,
        "author": {
            "name": "Автор блога",
            "role": "Начинающий backend-разработчик",
        },
        "tags": ["Python", "Django", "Backend"],
    }
    return render(request, "blog/index.html", context)


def about(request):
    context = {
        "project_title": "Backend Notes",
        "author_name": "Автор блога",
        "project": {
            "purpose": "Практика разработки веб-приложений на Django.",
            "stage": "Первый учебный этап",
        },
        "technologies": ["Python", "Django", "django-environ", "HTML"],
    }
    return render(request, "blog/about.html", context)
