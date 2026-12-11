from django.urls import path

from . import api, views

app_name = 'articles'

urlpatterns = [
    path('articles', views.ArticleListView.as_view(), name='list'),
    path('articles/create', views.ArticleCreateView.as_view(), name='create'),
    path('articles/<int:pk>/edit', views.ArticleUpdateView.as_view(), name='edit'),
    path('api/articles', api.collection, name='api-list'),
    path('api/articles/<int:pk>', api.detail, name='api-detail'),
]
