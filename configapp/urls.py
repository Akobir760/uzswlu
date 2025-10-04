from django.urls import path
from .views import * 

urlpatterns = [
    path("category/create/", CategoryAPIView.as_view()),
    path("subcategory/create/", SubCategoryAPIView.as_view()),
    path("language/", LanguageAPIView.as_view()),
    path("page/create/", PageAPIView.as_view()),
    path("content/create/", ContentAPIView.as_view()),
    path("content/text/create/", ContentTextAPIView.as_view()),
    path("content/file/create/", ContentFileAPIView.as_view()),
    path("content/image/create/", ContentImageAPIView.as_view()),
    path("content/video/create/", ContentVideoAPIView.as_view()),
]