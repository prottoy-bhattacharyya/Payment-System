from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('processing/', views.process_payment, name='process_payment'),
    path('fail/', views.fail, name='fail'),
    path('cancel/', views.cancel, name='cancel'),
    path('ipn/', views.ipn, name='ipn'),
]