from django.urls import path
from . import views

app_name = 'lottoapp'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('rounds/', views.round_list, name='round_list'),
    path('rounds/<int:round_no>/buy/', views.buy_ticket, name='buy_ticket'),
    path('my/tickets/', views.my_tickets, name='my_tickets'),
    path('manage/stats/', views.round_stats, name='round_stats'),
]