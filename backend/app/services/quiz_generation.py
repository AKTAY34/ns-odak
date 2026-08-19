"""
Mikro-Quiz Üretim Motoru (RAG Mimarisi)

Teknik Rapor Bölüm 3.1/3.2'de tanımlanan, yalnızca doğrulanmış kaynak
parçalarını bağlam olarak kullanan RAG tabanlı soru üretim bileşeninin
arayüz sözleşmesidir.
"""
from typing import TypedDict


class MicroQuiz(TypedDict):
    question: str
    options: list[str]
    correct_index: int
    source_fidelity_score: float  # bkz. Rapor Tablo 8 — eşik: 0.80


SOURCE_FIDELITY_THRESHOLD = 0.80


def generate_micro_quiz(topic_label: str, source_context: str) -> MicroQuiz:
    """
    Doğrulanmış kaynak metne dayanarak bir mikro-quiz sorusu üretir.

    Üretilen soru, kaynak sadakati eşiğinin (0.80) altında kalırsa
    kullanıcıya gösterilmeden filtrelenir (bkz. Rapor Bölüm 3.2).

    TODO: RAG pipeline entegrasyonu (embedding arama + LLM üretim + doğrulama).
    """
    raise NotImplementedError("RAG entegrasyonu geliştirme aşamasında eklenecektir.")
