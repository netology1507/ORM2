from django.db import models
from django.core.exceptions import ValidationError


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name='Название раздела')

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'
        ordering = ['name']

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    text = models.TextField(verbose_name='Текст')
    published_at = models.DateTimeField(verbose_name='Дата публикации')
    image = models.ImageField(upload_to='articles/', blank=True, null=True, verbose_name='Изображение')


    tags = models.ManyToManyField(Tag, related_name='articles', through='Scope', verbose_name='Разделы')

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-published_at']

    def __str__(self):
        return self.title


class Scope(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, verbose_name='Статья')
    tag = models.ForeignKey(Tag, on_delete=models.PROTECT, verbose_name='Тег')
    is_main = models.BooleanField(default=False, verbose_name='Основной раздел')

    class Meta:

        ordering = ['-is_main', 'tag__name']


        constraints = [
            models.UniqueConstraint(fields=['article', 'tag'], name='unique_article_tag'),
        ]
        verbose_name = 'Тематика статьи'
        verbose_name_plural = 'Тематики статьи'

    def clean(self):
        """
        Дополнительная валидация на уровне модели.
        Не позволяет сделать основным более одного тега.
        """
        if self.is_main:

            existing_main_scope = Scope.objects.filter(article=self.article, is_main=True).exclude(pk=self.pk)
            if existing_main_scope.exists():
                raise ValidationError('У статьи может быть только один основной раздел.')

    def save(self, *args, **kwargs):
        # Вызываем full_clean() перед сохранением, чтобы сработала наша логика в clean()
        self.full_clean()
        super().save(*args, **kwargs)
