"""
İçerik Sınıflandırma Servisi (NLP Modülü)

Teknik Rapor Bölüm 3.1 / Tablo 6'da tanımlanan NLP sınıflandırma
bileşeninin arayüz sözleşmesidir. Gerçek model entegrasyonu
(fine-tuned sınıflandırıcı) geliştirme sürecinde eklenecektir.
"""
from typing import TypedDict


class ClassificationResult(TypedDict):
    topic: str
    subtopic: str
    confidence: float


def classify_content(text: str) -> ClassificationResult:
    """
    Tüketilen içeriği konu/alt konu etiketleriyle sınıflandırır.

    TODO: Fine-tuned Türkçe sınıflandırma modeli entegrasyonu (bkz. Rapor 3.2).
    """
    raise NotImplementedError("Model entegrasyonu geliştirme aşamasında eklenecektir.")
