from rest_framework import serializers
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
from .models import Book

class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = ['id', 'title', 'content', 'subtitle', 'author', 'isbn', 'price']

    def validate(self, data):
        title = data.get('title', None)
        author = data.get('author', None)


        if not title.isalpha():
            raise ValidationError(
                {
                    "status": False,
                    "message": "Title must contain only alphabetic characters"
                }
            )
        if Book.objects.filter(title=title, author=author).exists():
            raise ValidationError(
                {
                    "status": False,
                    "message": "Kitob sarlavhasi va muallifi bir xil bo'lishi mumkin emas"
                }
            )
        return data


    def validate_price(self, price):
        if price <= 0 or price > 999999999999:
            raise ValidationError(
                {
                    "status": False,
                    "message": "Price must be greater than zero and less than 999999999999"
                }
            )
        return price


# class BookSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     title = serializers.CharField(max_length=255)
#     content = serializers.CharField()
#     subtitle = serializers.CharField(max_length=255, required=False)
#     author = serializers.CharField(max_length=255)
#     isbn = serializers.CharField(max_length=13)
#     price = serializers.DecimalField(max_digits=10, decimal_places=2)