import json

from django.core.exceptions import RequestDataTooBig
from django.http import JsonResponse
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt

from .forms import ArticleForm
from .models import Article


def serialize(article):
    return {
        'id': article.pk,
        'title': article.title,
        'content': article.content,
        'created_at': article.created_at.isoformat(),
        'updated_at': article.updated_at.isoformat(),
    }


def save_article(request, article=None):
    if request.content_type != 'application/json':
        return JsonResponse({'error': 'Ожидается application/json.'}, status=415)

    try:
        data = json.loads(request.body.decode('utf-8'))
    except RequestDataTooBig:
        return JsonResponse({'error': 'Запрос слишком большой.'}, status=413)
    except (ValueError, RecursionError):
        return JsonResponse({'error': 'Некорректный JSON.'}, status=400)

    if not isinstance(data, dict):
        return JsonResponse({'error': 'Ожидается JSON-объект.'}, status=400)

    for name in ('title', 'content'):
        value = data.get(name)
        if not isinstance(value, str):
            return JsonResponse({'errors': {name: 'Ожидается строка.'}}, status=422)
        try:
            value.encode('utf-8')
        except UnicodeEncodeError:
            return JsonResponse({'errors': {name: 'Некорректные символы.'}}, status=422)

    form = ArticleForm(data, instance=article)
    if not form.is_valid():
        errors = {name: messages[0] for name, messages in form.errors.items()}
        return JsonResponse({'errors': errors}, status=422)

    saved = form.save()
    if article is not None:
        return JsonResponse(serialize(saved))
    location = reverse('articles:api-detail', args=[saved.pk])
    return JsonResponse(serialize(saved), status=201, headers={'Location': location})


def method_not_allowed(allowed):
    return JsonResponse(
        {'error': 'Метод не поддерживается.'}, status=405, headers={'Allow': allowed}
    )


# The local API accepts JSON and does not use cookie authentication.
@csrf_exempt
def collection(request):
    if request.method == 'GET':
        return JsonResponse([serialize(article) for article in Article.objects.all()], safe=False)
    if request.method == 'POST':
        return save_article(request)
    return method_not_allowed('GET, POST')


@csrf_exempt
def detail(request, pk):
    if request.method not in ('GET', 'PUT'):
        return method_not_allowed('GET, PUT')
    article = Article.objects.filter(pk=pk).first()
    if article is None:
        return JsonResponse({'error': 'Статья не найдена.'}, status=404)
    if request.method == 'GET':
        return JsonResponse(serialize(article))
    return save_article(request, article)
