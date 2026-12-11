from django.core.validators import MaxLengthValidator
from django.db import models


class Article(models.Model):
    title = models.CharField('Заголовок', max_length=160)
    content = models.TextField('Текст статьи', validators=[MaxLengthValidator(20000)])
    created_at = models.DateTimeField('Создана', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлена', auto_now=True)

    class Meta:
        ordering = ['-pk']
        verbose_name = 'статья'
        verbose_name_plural = 'статьи'

    def __str__(self):
        return self.title
