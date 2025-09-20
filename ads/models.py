"""Data models for the bulletin board app."""
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Advertisement(models.Model):
    """An advertisement posted by an authenticated user."""
    title = models.CharField('Заголовок', max_length=200)
    body = models.TextField('Текст объявления')
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ads', verbose_name='Автор')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Объявление'
        verbose_name_plural = 'Объявления'

    def __str__(self) -> str:
        """Return readable representation."""
        return f"{self.title} (#{self.pk})"


class Comment(models.Model):
    """A comment left on an advertisement."""
    ad = models.ForeignKey(Advertisement, on_delete=models.CASCADE, related_name='comments', verbose_name='Объявление')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments', verbose_name='Автор')
    body = models.TextField('Комментарий')
    created_at = models.DateTimeField('Создано', auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self) -> str:
        """Return readable representation."""
        return f"Комментарий #{self.pk} к объявлению #{self.ad_id}"
