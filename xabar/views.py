from rest_framework import generics,permissions
from rest_framework.generics import CreateAPIView
from .models import Bulimlar,Yangilik,Comment
from .serializers import NewsKurish , NewsKurishDetail , Comment , CommentKurish , CategoryKurish , CategoryYangiliklari
# Create your views here.

class Categoriya(generics.ListAPIView):
    queryset = Bulimlar.objects.all()
    serializer_class = CategoryKurish

class CategoriyaDetail(generics.ListAPIView):
    queryset = Bulimlar.objects.all()
    serializer_class = CategoryYangiliklari

class News(generics.ListAPIView):
    queryset = Yangilik.objects.all()
    serializer_class = NewsKurish

class NewsDetail(generics.ListAPIView):
    queryset = Yangilik.objects.all()
    serializer_class = NewsKurishDetail

class CammentYozish(CreateAPIView):
    serializer_class = CommentKurish
    permission_classes = [permissions.IsAuthenticated]

    def notnull(self, serializer):
        news_id = self.kwargs['news_id']
        news = Yangilik.objects.get(id=news_id)
        serializer.save(news=news)
