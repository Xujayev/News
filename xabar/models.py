from django.db import models
# Create your models here.

class Bulimlar(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Yangilik(models.Model):
    category = models.ForeignKey(
        Bulimlar,
        on_delete=models.CASCADE,
        related_name='news'
    )
    title = models.CharField(max_length=255)
    body = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    photo = models.ImageField()

    
class Comment(models.Model):
    news = models.ForeignKey(
        Yangilik,
        on_delete=models.CASCADE,
        related_name='comments'
    )
    text = models.CharField(max_length=255)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text

    
