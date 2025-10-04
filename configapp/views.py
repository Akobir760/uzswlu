from django.shortcuts import render
from rest_framework.views import Response
from rest_framework.views import APIView
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from .serializers import *
from .models import *

class CategoryAPIView(APIView):
    @swagger_auto_schema(request_body=CategorySerializer)
    def post(self, request):
        serializer = CategorySerializer(data = request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(data=serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request):
        categories = CategoryModel.objects.all()
        serializer = CategorySerializer(categories, many = True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    
class SubCategoryAPIView(APIView):
    @swagger_auto_schema(request_body=SubCategorySerializer)
    def post(self, request):
        serializer = SubCategorySerializer(data = request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, reuqest):
        sub_categories = SubCategoryModel.objects.all()
        serializer = SubCategorySerializer(sub_categories, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    

class PageAPIView(APIView):
    @swagger_auto_schema(request_body=PageSerializer)
    def post(self, request):
        serializer = PageSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):
        pages = PageModels.objects.all()
        serializer = PageSerializer(pages, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    

class ContentAPIView(APIView):
    @swagger_auto_schema(request_body=ContentSerializer)
    def post(self, request):
        serializer = ContentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):
        contents = Content.objects.all()
        serializer = ContentSerializer(contents, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    

class ContentTextAPIView(APIView):
    @swagger_auto_schema(request_body=ContentTextSerializer)
    def post(self, request):
        serializer = ContentTextSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):
        contents = ContentText.objects.all()
        serializer = ContentTextSerializer(contents, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    

class ContentFileAPIView(APIView):
    @swagger_auto_schema(request_body=ContentFileSerializer)
    def post(self, request):
        serializer = ContentFileSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):
        contents = ContentFile.objects.all()
        serializer = ContentFileSerializer(contents, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    

class ContentImageAPIView(APIView):
    @swagger_auto_schema(request_body=ContentImageSerializer)
    def post(self, request):
        serializer = ContentImageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):
        contents = ContentImage.objects.all()
        serializer = ContentImageSerializer(contents, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    

class ContentVideoAPIView(APIView):
    @swagger_auto_schema(request_body=ContentVideoSerializer)
    def post(self, request):
        serializer = ContentVideoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):
        contents = ContentVideo.objects.all()
        serializer = ContentVideoSerializer(contents, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    

class LanguageAPIView(APIView):
    @swagger_auto_schema(request_body=LanguageSerializer)
    def post(self, request):
        serializer = LanguageSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(data=serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self, request):
        langs = Language.objects.all()
        serializer = LanguageSerializer(langs, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    



