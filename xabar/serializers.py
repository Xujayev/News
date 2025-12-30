from rest_framework import serializers
from .models import Bulimlar,Yangilik,Comment

class NewsKurish(serializers.ModelSerializer):
    class Meta:
        model = Yangilik
        fields = ['id', 'title', 'created', 'photo']

class CommentKurish(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'text', 'created']



class CategoryKurish(serializers.ModelSerializer):
    class Meta:
        model = Bulimlar
        fields = ['id', 'name']


class NewsKurishDetail(serializers.ModelSerializer):
    comments = CommentKurish(many=True, read_only=True)
    category = serializers.StringRelatedField()

    class Meta:
        model = Yangilik
        fields = ['id', 'title', 'body', 'category', 'created', 'comments']


class CategoryYangiliklari(serializers.ModelSerializer):
    news = NewsKurish(many=True, read_only=True)

    class Meta:
        model = Bulimlar
        fields = ['id', 'name', 'news']

