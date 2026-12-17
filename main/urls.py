from django.urls import include, path
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('parcel_list/', views.parcel_list, name='parcel_list'),
    path('parcel/<int:parcel_id>/', views.parcel_detail, name='parcel_detail'),
    path('parcel/search/', views.parcel_search, name='parcel_search_form'),
    path('parcel/search/<str:parcel_number>/', views.parcel_search, name='parcel_search'),
]