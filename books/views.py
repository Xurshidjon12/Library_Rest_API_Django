from django.shortcuts import get_object_or_404, render
from .models import Book
from .serializers import BookSerializer
from rest_framework import generics, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
# Create your views here.



# class BookListApiView(generics.ListAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookListApiView(APIView):

    def get(self, request):
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True).data
        data = {
            "status": f"Returned {len(books)} books",
            "books": serializer
        }
        return Response(data)

# class BookCreateApiView(generics.CreateAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookCreateApiView(APIView):
    def post(self, request):
        serializer = BookSerializer(data=request.data)

        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({
                "status": "Books created successfully",
                "books": serializer.data
            })
        else:
            return Response({
                "status": "Books creation failed",
                "message": "Invalid data"
            }, status=status.HTTP_400_BAD_REQUEST)      

        return Response(serializer.errors, status=400) 



# class BookDetailApiView(generics.RetrieveAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookDetailApiView(APIView):

    def get(self, request, pk):
        try:
            book = Book.objects.get(pk=pk)
            serializer_data = BookSerializer(book).data

            data = {
                "status": "Book retrieved successfully",
                "book": serializer_data
            }
            return Response(data)
        except Book.DoesNotExist:
            return Response({
                "status": "Book not exists", 
                "message": "Book is not found"
            }, status=status.HTTP_404_NOT_FOUND)


# class BookDeleteApiView(generics.DestroyAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookDeleteApiView(APIView):

    def delete(self, request, pk):
        try:
            book = Book.objects.get(pk=pk)
            book.delete()
            return Response({
                "status": "Book deleted successfully"
            })
        except Exception:
            return Response({
                "status": "Book not exists",
                "message": "Book is not found"
            }, status=status.HTTP_404_NOT_FOUND)



# class BookUpdateApiView(generics.UpdateAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer



class BookUpdateApiView(APIView):

    def put(self, request, pk):
        book = get_object_or_404(Book, pk=pk)
        data = request.data
        serializer = BookSerializer(instance=book, data=data, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response({
                "status": "Book updated successfully",
                "book": serializer.data
            })
        else:
            return Response({
                "status": "Book update failed",
                "message": "Invalid data"
            }, status=status.HTTP_400_BAD_REQUEST)
        



class BookListCreateApiView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookUpdateDeleteApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer



class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer





@api_view(['GET'])
def book_list_view(request, *args, **kwargs):
    books = Book.objects.all()
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)