from django.urls import path, include

from .serializers import ReviewCreateSerializer
from .views import (UserProfileListAPIView, UserProfileDetailAPIView, CourierProductViewSet,
                    CategoryListAPIView, CategoryDetailAPIView,
                    StoreListAPIView, StoreDetailAPIEView,OrderViewSet, ReviewCreateAPIView,
                    ReviewEditAPIView, OrderStatusListView, OrderStatusDetailView, StoreViewSet, RegisterView, LoginView, LogoutView)
from rest_framework.routers import SimpleRouter

router = SimpleRouter()
router.register(r'store_create',StoreViewSet)
router.register(r'order', OrderViewSet )
router.register(r'courier_product', CourierProductViewSet)



urlpatterns = [
    path('', include(router.urls)),
    path('users/', UserProfileListAPIView.as_view(),name= 'user_list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('category/', CategoryListAPIView.as_view(), name= 'category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(),name='category_detail'),
    path('store/', StoreListAPIView.as_view(), name='store_list'),
    path('store/<int:pk>/', StoreDetailAPIEView. as_view(), name='store_detail'),
    path('review/create/',ReviewCreateAPIView.as_view(),name='review_create'),
    path('review/create/<int:pk>',ReviewEditAPIView.as_view(), name='review_edit'),
    path('order_status/', OrderStatusListView.as_view(), name='order_list'),
    path('order_status/<int:pk>/', OrderStatusDetailView.as_view(), name='order_list'),
    path('register/', RegisterView.as_view(), name='register' ),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout')

]
