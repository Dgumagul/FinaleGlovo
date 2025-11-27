from rest_framework import viewsets, generics, status, permissions
from .models import (UserProfile, Category, Store,
                    Order, CourierProduct,Review)
from .serializers import (UserProfileListSerializer, UserProfileDetailSerializer, CategoryListSerializer, CategoryDetailSerializer,
                        StoreListSerializer, StoreDetailSerializer,
                        OrderSerializer, CourierProductSerializer, ReviewCreateSerializer,
                          OrderStatusSerializer, StoreCreateSerializer, UserLoginSerializer, UserRegisterSerializer)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter,OrderingFilter
from .paginations import StorePagination, ProductPagination
from .permissions import ChekRolePermission, ChekCourierPermission, CreateStorePermission
from rest_framework.response import Response
from rest_framework_simplejwt.views import  TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class LoginView(TokenObtainPairView):
    serializer_class = UserLoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileListSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)

class UserProfileDetailAPIView(generics.ListAPIView):
    queryset =  UserProfile.objects.all()
    serializer_class = UserProfileDetailSerializer

class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializer

class CategoryDetailAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializer

class StoreListAPIView(generics.ListAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category']
    search_fields = ['store_name']
    ordering_fields = ['created_date']
    pagination_class = StorePagination
    permission_classes = [permissions.IsAuthenticated]


class StoreDetailAPIEView(generics.RetrieveAPIView):
    queryset = Store.objects.all()
    serializer_class = StoreDetailSerializer



class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [ChekRolePermission]

    def get_queryset(self):
        return Order.objects.filter(client=self.request.user)


class OrderStatusListView(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderStatusSerializer


    def get_queryset(self):
        return Order.objects.filter(client=self.request.user)

class OrderStatusDetailView(generics.RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderStatusSerializer

    def get_queryset(self):
        return Order.objects.filter(client=self.request.user)

class CourierProductViewSet(viewsets.ModelViewSet):
    queryset = CourierProduct.objects.all()
    serializer_class = CourierProductSerializer
    permission_classes = [ChekCourierPermission]


class ReviewCreateAPIView(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer
    permission_classes = [ChekRolePermission]


class ReviewEditAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewCreateSerializer
    permission_classes = [ChekRolePermission]

    def get_queryset(self):
        return Review.objects.filter(client=self.request.user)

class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreCreateSerializer
    permission_classes = [CreateStorePermission]

    def get_queryset(self):
        return Store.objects.filter(owner=self.request.user)






