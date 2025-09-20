"""URL routes for the ads app."""
from django.urls import path
from . import views

app_name = 'ads'

urlpatterns = [
    path('', views.AdListView.as_view(), name='list'),
    path('ads/create/', views.AdCreateView.as_view(), name='create'),
    path('ads/<int:pk>/', views.AdDetailView.as_view(), name='detail'),
    path('ads/<int:pk>/edit/', views.AdUpdateView.as_view(), name='edit'),
    path('ads/<int:pk>/delete/', views.AdDeleteView.as_view(), name='delete'),
    path('ads/<int:pk>/comment/', views.add_comment, name='comment'),
    path('comments/<int:pk>/delete/', views.CommentDeleteView.as_view(), name='comment_delete'),
]
