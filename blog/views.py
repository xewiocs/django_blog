from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import render

from .data import CATEGORIES, POSTS


def index(request):
    context = {
        "title": "Блог Рика и Морти",
        "blog_title": "Блог Рика и Морти",
        "description": "Учебный блог о программировании, Python и разработке.",
        "posts_count": len([post for post in POSTS if post["is_published"]]),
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
    q = request.GET.get("q", "").strip()
    cat = request.GET.get("cat", "").strip()
    filtered_posts = [post for post in POSTS if post["is_published"]]

    if cat:
        filtered_posts = [post for post in filtered_posts if post["category"]["slug"] == cat]
    if q:
        needle = q.casefold()
        filtered_posts = [
            post for post in filtered_posts
            if needle in post["title"].casefold() or needle in post["description"].casefold()
        ]

    total_count = len(filtered_posts)
    paginator = Paginator(filtered_posts, 5)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "blog/post_list.html", {
        "title": "Публикации",
        "categories": CATEGORIES,
        "page_obj": page_obj,
        "q": q,
        "cat": cat,
        "total_count": total_count,
    })


def post_detail(request, post_slug):
    post = next(
        (item for item in POSTS if item["is_published"] and item["slug"] == post_slug),
        None,
    )
    if post is None:
        raise Http404("Публикация не найдена")
    return render(request, "blog/post_detail.html", {"title": post["title"], "post": post})
