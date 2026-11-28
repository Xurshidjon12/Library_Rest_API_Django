from django.urls import path
from .views import BookListApiView, book_list_view, BookDetailApiView, \
    BookDeleteApiView, BookUpdateApiView, BookCreateApiView, BookListCreateApiView, \
    BookUpdateDeleteApiView, BookViewSet
from rest_framework.routers import SimpleRouter




router = SimpleRouter()
router.register('book', BookViewSet, basename='book')



urlpatterns = [
    # path('books/', BookListApiView.as_view(), name='book-list'),
    # path('books/create/', BookCreateApiView.as_view(), name='book-create'),
    # path('books/<int:pk>/', BookDetailApiView.as_view(), name='book-detail'),
    # path('books/<int:pk>/delete/', BookDeleteApiView.as_view(), name='book-delete'),
    # path('books/<int:pk>/update/', BookUpdateApiView.as_view(), name='book-update'),
    # path('books/list-create/', BookListCreateApiView.as_view(), name='book-list-create'),
    # path('books/<int:pk>/update-delete/', BookUpdateDeleteApiView.as_view(), name='book-update-delete'),

    # path('bookss/', book_list_view, name='book-list-view'),


] 


urlpatterns = urlpatterns + router.urls