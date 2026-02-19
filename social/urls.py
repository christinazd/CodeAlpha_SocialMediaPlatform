from django.urls import path
from . import views

app_name = 'social'

urlpatterns = [
    path('follow/<str:username>/', views.follow_toggle_view, name='follow_toggle'),
    path('post/<int:post_id>/like/', views.like_toggle_view, name='like_toggle'),
]
