from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from . import serializers
from . import models
from drf_spectacular.utils import extend_schema
# Create your views here.


class HelloView(APIView):
    def get(self,request):
        return Response({"text":{"Salom"}})
    
class TodoModelviewSet(ModelViewSet):
    """
    CRUD operations for authenticated user notes
    """
    permission_classes = [IsAuthenticated]
    serializer_class = serializers.TodoSerializer
    queryset = models.Todo.objects.all()
    
    
    def perform_create(self, serializer):
        serializer.save(user = self.request.user)
    
    
    @extend_schema(
        summary="Bitta obyektni olish",
        # tags="Crud funksiyalarning yoli"
        
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
      
    @extend_schema(
        summary=" obyektni yaratish"
    )  
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
      
    @extend_schema(
        summary="Obyektni toliq yangilash"
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
      
    @extend_schema(
        summary="Qisman yangilash"
    )
    def partial_update(self, request, *args, **kwargs):
        return super().partial_update(request, *args, **kwargs)
    
      
    @extend_schema(
        summary="Ochirish"
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

