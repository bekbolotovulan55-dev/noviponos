from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from .models import (Country, UserProfile, City, Service,
                     Hotel, Hotel_image, Room, Room_image,
                     Booking, Review)
class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']



class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name', 'city_image']



class Hotel_imageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel_image
        fields = ['hotel_image']

class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'



class HotelListSerializer(serializers.ModelSerializer):
    hotel_image = Hotel_imageSerializer(read_only=True, many=True)
    avg_rating = serializers.SerializerMethodField()
    count_review = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name','hotel_image', 'avg_rating', 'count_review']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_review(self, obj):
        return obj.get_count_review()


class CityDetailSerializer(serializers.ModelSerializer):
    city_hotel = HotelListSerializer(many=True)
    class Meta:
        model = City
        fields = ['city_name', 'city_image', 'city_hotel']


class ServiceNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ['service_name', 'service_image']



class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'


class RoomListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id','room_type', 'hotel_number',
                  'room_status','max_guest', 'room_description']


class Room_imageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room_image
        fields = ['room_image']


class RoomDetailSerializer(serializers.ModelSerializer):
    room_image = Room_imageSerializer(read_only=True, many=True)
    class Meta:
        model = Room
        fields = ['room_type', 'hotel_number',
                  'room_description', 'room_image']


class ReviewListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id','user','text']

class ReviewDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['user', 'text', 'rating', 'created_date']


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'



class HotelDetailSerializer(serializers.ModelSerializer):
    city = CityListSerializer()
    country = CountrySerializer()
    hotel_image = Hotel_imageSerializer(read_only=True, many=True)
    service = ServiceNameSerializer(many=True)
    owner = UserProfileNameSerializer()
    hotel_room = RoomListSerializer(many=True)
    hotel_review = ReviewListSerializer(many=True)
    avg_rating = serializers.SerializerMethodField()
    count_review = serializers.SerializerMethodField()
    class Meta:
        model = Hotel
        fields = ['hotel_name','city','country','hotel_star','street',
                  'link_map','postal_index','service','description',
                  'owner', 'hotel_room', 'hotel_review','avg_rating','count_review']


    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_review(self, obj):
        return obj.get_count_review()

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

