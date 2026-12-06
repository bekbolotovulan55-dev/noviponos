from rest_framework import routers
from django.urls import path, include
from .views import (CountryViewSet, UserProfileViewSet, CityListAPIView, CityDetailAPIView,
                    ServiceViewSet, HotelListAPIView,HotelCraeteAPIView, HotelDetailAPIView,
                    Hotel_imageViewSet, RoomListAPIView, RoomDetailAPIView, Room_imageViewSet,
                    BookingViewSet, ReviewDetailAPIView, ReviewListAPIView, ReviewCreateAPIView,
                    ReviewUpdateAPIView , RegisterView, LoginView, LogoutView)

router = routers.SimpleRouter()

router.register(r'country', CountryViewSet)
router.register(r'user', UserProfileViewSet)
router.register(r'service', ServiceViewSet)
router.register(r'hotel_image', Hotel_imageViewSet)
router.register(r'room_image', Room_imageViewSet)
router.register(r'booking', BookingViewSet)


urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),

    path('city/', CityListAPIView.as_view(), name='city_list'),
    path('city/<int:pk>/', CityDetailAPIView.as_view(), name='city_detail'),
    path('hotel/', HotelListAPIView.as_view(), name='hotel_list'),
    path('hotel/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel_detail'),
    path('hotel/create/', HotelCraeteAPIView.as_view(), name='hotel_create'),
    path('room/', RoomListAPIView.as_view(), name='room_list'),
    path('room/<int:pk>/', RoomDetailAPIView.as_view(), name='room_detail'),
    path('review/', ReviewListAPIView.as_view(), name='review_list'),
    path('review/<int:pk>/', ReviewDetailAPIView.as_view(), name='review_detail'),
    path('review/<int:pk>/update/', ReviewUpdateAPIView.as_view(), name='review_update'),
    path('review/create/', ReviewCreateAPIView.as_view(), name='review_create'),
]