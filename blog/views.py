from django.shortcuts import render

from .data import CATEGORIES, POSTS


def index(request):
    context = {
        "title": "Блог Рика и Морти",
        "blog_title": "Блог Рика и Морти",
        "description": "Учебный блог о программировании, Python и разработке.",
        "posts_count": 18,
        "author": {
            "name": "Троянский Данил",
            "role": "Начинающий backend-разработчик",
        },
        "tags": ["Python", "Django", "Мультивселенная"],
    }
    return render(request, "blog/index.html", context)


def about(request):
    context = {
        "title": "О проекте",
        "project_title": "Блог Рика и Морти",
        "author_name": "Троянский Данил",
        "project": {
            "purpose": "Практика разработки веб-приложений на Django.",
            "stage": "Учебный блог с лентой публикаций",
        },
        "technologies": ["Python", "Django", "django-environ", "HTML"],
        "status": "beta",
    }
    return render(request, "blog/about.html", context)


def post_list(request):
    published_posts = [post for post in POSTS if post["is_published"]]
    return render(request, "blog/post_list.html", {
        "title": "Публикации",
        "categories": CATEGORIES,
        "posts": published_posts,
    })
