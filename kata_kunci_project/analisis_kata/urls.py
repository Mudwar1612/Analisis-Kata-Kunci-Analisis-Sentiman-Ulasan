from . import views
from django.urls import path

urlpatterns = [
    path('', views.index_html, name='index_html'),
    path('hapus-histori/', views.hapus_histori, name='hapus_histori'),
    path('about/', views.about_html, name='about_html')
]
