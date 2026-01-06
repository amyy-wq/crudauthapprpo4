from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Автор поста")
    title = models.CharField("Заголовок поста", max_length=255)
    content = models.TextField("Описание")
    image = models.ImageField("Картинка", upload_to="posts/", blank=True, null=True)
    created_at = models.DateTimeField("Дата и время публикации", auto_now_add=True)
    updated_at = models.DateTimeField("Дата и время последнего редактирования", auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Пост"
        verbose_name_plural = "Посты"

# 🔹 Модель профиля с аватаркой
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return f'{self.user.username} Profile'

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, 'profile'):
        instance.profile.save()