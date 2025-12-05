from django.urls import path,include 
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView,SpectacularSwaggerView

from . import views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)



router = DefaultRouter()
router.register("",views.TodoModelviewSet)

urlpatterns = [
    path('', views.HelloView.as_view(),name="hello"),
    path('api/login/', TokenObtainPairView.as_view(),name='login'),
    path('api/refresh/', TokenRefreshView.as_view(), name='token_refresh'), 
     path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(), name='swagger-ui'),   
    path('api/',include(router.urls)),
    
]
