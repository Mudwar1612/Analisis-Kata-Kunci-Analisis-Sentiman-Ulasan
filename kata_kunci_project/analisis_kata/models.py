from django.db import models

class Keyword(models.Model):
    keyword = models.CharField(max_length=255)  # Menyimpan kata kunci atau karakter spesial
    frequency = models.IntegerField()  # Menyimpan frekuensi kemunculan kata/karakter
    is_special = models.BooleanField(default=False)  # Menandai apakah ini karakter spesial (True) atau kata biasa (False)

    def __str__(self):
        return f"{self.keyword} - {self.frequency} ({'Special' if self.is_special else 'Keyword'})"


class SentimentAnalysis(models.Model):
    text = models.TextField(verbose_name="Input Text")  # Teks ulasan yang dianalisis
    sentiment_label = models.CharField(
        max_length=10,
        choices=[
            ('positive', 'Positive'),
            ('neutral', 'Neutral'),
            ('negative', 'Negative'),
        ],
        verbose_name="Sentiment Label"
    )  # Label sentimen: positif, netral, atau negatif
    sentiment_score = models.FloatField(verbose_name="Sentiment Score")  # Skor sentimen (misal: dari TextBlob)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created At")  # Tanggal/waktu data dibuat

    def __str__(self):
        return f"{self.text[:50]} - {self.sentiment_label} ({self.sentiment_score})"
