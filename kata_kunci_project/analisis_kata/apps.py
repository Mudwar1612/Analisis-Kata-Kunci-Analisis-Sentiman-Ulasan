from django.apps import AppConfig

# Konfigurasi aplikasi Django untuk modul analisis_kata
class AnalisisKataConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField' # Mengatur tipe default untuk primary key otomatis 
    name = 'analisis_kata'      # Nama aplikasi seperti yang terdaftar dalam proyek Django
