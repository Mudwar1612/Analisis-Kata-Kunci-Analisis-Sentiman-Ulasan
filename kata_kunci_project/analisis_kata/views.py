from django.shortcuts import render, redirect
from .models import Keyword, SentimentAnalysis
from collections import Counter
import re
from deep_translator import GoogleTranslator
from textblob import TextBlob

def index_html(request):
    combined_data = None  
    sentiment_data = None  # Variabel untuk hasil analisis sentimen
    deskripsi_input = "" 

    if request.method == 'POST':  # Memastikan request yang masuk adalah POST
        deskripsi = request.POST.get('deskripsi')  # Mengambil input teks dari pengguna
        deskripsi_input = deskripsi  # Menyimpan input untuk ditampilkan kembali di text area

        # Ekstraksi kata-kata dan karakter spesial dari teks
        kata_list = re.findall(r'\b\w+\b', deskripsi.lower())  # Mengambil kata-kata
        special_list = re.findall(r'[^\w\s]', deskripsi)  # Mengambil karakter spesial

        # Hitung frekuensi kata dan karakter spesial
        kata_counter = Counter(kata_list) 
        special_counter = Counter(special_list)  # Inisialisasi special_counter

        # Menyimpan kata kunci biasa ke database
        for kata, freq in kata_counter.items():
            Keyword.objects.get_or_create(  
                keyword=kata,
                defaults={'frequency': freq, 'is_special': False}  
            )

        # Menyimpan karakter spesial ke database
        for char, freq in special_counter.items():
            Keyword.objects.get_or_create(  
                keyword=char,
                defaults={'frequency': freq, 'is_special': True}  
            )

        # Mengambil kata kunci dari database untuk ditampilkan
        keywords = [
            {'name': keyword.keyword, 'frequency': keyword.frequency}
            for keyword in Keyword.objects.all().filter(is_special=False).order_by('-frequency')
        ]

        # Memproses karakter spesial untuk ditampilkan
        special_chars = [
            {'name': char, 'frequency': freq}
            for char, freq in special_counter.items()
        ]
        special_chars = sorted(special_chars, key=lambda x: -x['frequency'])

        # Gabungkan data kata kunci dan karakter spesial
        combined_data = keywords + special_chars

        # Analisis sentimen ulasan
        translator = GoogleTranslator(source='id', target='en')
        reviews = deskripsi.split('.')  # Membagi teks menjadi kalimat-kalimat
        sentiment_data = []
        for review in reviews:
            if review.strip():  # Memastikan review tidak kosong
                translated_review = translator.translate(review)
                analysis = TextBlob(translated_review)
                polarity = analysis.polarity
                if polarity > 0:
                    sentiment = "positive"
                elif polarity < 0:
                    sentiment = "negative"
                else:
                    sentiment = "neutral"
                # Menyimpan hasil analisis sentimen ke database
                SentimentAnalysis.objects.create(
                    text=review,
                    sentiment_label=sentiment,
                    sentiment_score=polarity
                )
                sentiment_data.append({'text': review, 'sentiment': sentiment})

    return render(request, 'analisis_kata/index.html', {
        'combined_data': combined_data,  # Data hasil analisis
        'deskripsi_input': deskripsi_input,  # Input teks pengguna
        'sentiment_data': sentiment_data  # Data hasil analisis sentimen
    })

def hapus_histori(request):
    Keyword.objects.all().delete()
    SentimentAnalysis.objects.all().delete()  # Hapus juga data sentimen
    return redirect('/')

def about_html(request):
    return render(request, 'analisis_kata/about.html')