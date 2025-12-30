from django.urls import path
from .views import Categoriya , CategoriyaDetail , News , NewsDetail ,CammentYozish

urlpatterns = [
    path('categoriyalar/', Categoriya.as_view()),
    path('categoriya/<int:pk>/',CategoriyaDetail.as_view()),
    path('news/', News.as_view()),
    path('news/<int:pk>/', NewsDetail.as_view()),
    path('news/<int:news_id>/comment/', CammentYozish.as_view()),
]