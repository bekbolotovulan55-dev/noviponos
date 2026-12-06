from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class Country(models.Model):
    country_name = models.CharField(max_length=64,unique=True)
    country_image = models.ImageField(upload_to='photo_country/')

    def __str__(self):
        return self.country_name

class UserProfile(AbstractUser):
    Role_Choices = (
        ('client','client'),
        ('owner', 'owner')
    )
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                       MaxValueValidator(100)], null=True, blank=True)
    phone_number = PhoneNumberField()
    user_image = models.ImageField(upload_to='photo_user/', null=True, blank=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    role = models.CharField(max_length=32, choices=Role_Choices, default='client')
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}-{self.last_name}'


class City(models.Model):
    city_name = models.CharField(max_length=64,unique=True)
    city_image = models.ImageField(upload_to='photo_city/')
    country = models.ForeignKey(Country, on_delete=models.CASCADE)


    def __str__(self):
        return self.city_name


class Service(models.Model):
    service_name = models.CharField(max_length=64,unique=True)
    service_image = models.ImageField(upload_to='photo_service/')

    def __str__(self):
        return self.service_name


class Hotel(models.Model):
    hotel_name = models.CharField(max_length=64,unique=True)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='city_hotel')
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    hotel_star = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1, 6)], null=True, blank=True)
    street = models.CharField(max_length=64, null=True, blank=True)
    link_map = models.URLField(null=True, blank=True)
    postal_index = models.PositiveSmallIntegerField()
    service = models.ManyToManyField(Service)
    description = models.TextField(null=True, blank=True)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)


    def __str__(self):
        return f'{self.hotel_name}-{self.hotel_star}'

    def get_avg_rating(self):
        ratings = self.hotel_review.all()
        if ratings.exists():
            return round(sum(i.rating for i in ratings) / ratings.count(),2)
        return 0
    def get_count_review(self):
        return self.hotel_review.count()

class Hotel_image(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_image')
    hotel_image = models.ImageField(upload_to='photo_hotel/')


class Room(models.Model):
    Type_Choices = (
        ('люкс', 'люкс'),
        ('полулюкс', 'полулюкс'),
        ('стандарт', 'стандарт'),
        ('эконом', 'эконом'),
        ('семейный', 'семейный'),
        ('одноместный', 'одноместный'),
    )
    Status_room = (
        ('свободен', 'свободен'),
        ('забронирован', 'забронирован'),
        ('занят', 'занят'),
    )
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_room')
    hotel_number = models.PositiveSmallIntegerField(unique=True)
    room_type = models.CharField(max_length=32, choices=Type_Choices)
    room_status = models.CharField(max_length=32, choices=Status_room)
    price = models.PositiveSmallIntegerField()
    room_description = models.TextField()
    max_guest = models.PositiveSmallIntegerField()

    def __str__(self):
        return f'{self.hotel_number}-{self.hotel.hotel_name}'

class Room_image(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='room_image')
    room_image = models.ImageField(upload_to='photo_room/')


class Booking(models. Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.hotel.hotel_name}-{self.room.hotel_number}'

class Review(models. Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='hotel_review')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    text = models.TextField(null=True, blank=True)
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1, 11)],
                                              null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.first_name}-{self.hotel.hotel_name}'