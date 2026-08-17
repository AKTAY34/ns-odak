"""
NS-ODAK Backend API — Giriş Noktası

Bu dosya, Teknik Rapor Bölüm 3.1 ve Tablo 6/7'de tanımlanan backend
mimarisinin başlangıç iskeletidir. Uç noktalar (endpoints) geliştirme
sürecinde app/api/ altında modüler olarak eklenecektir.
"""
from fastapi import FastAPI

app = FastAPI(
    title="NS-ODAK API",
    description="NSosyal içerik akışını mikro-quiz ve kişisel bilgi haritasına dönüştüren backend servisi.",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    """Servis ayakta mı kontrolü (CI/CD pipeline için)."""
    return {"status": "ok", "service": "ns-odak-backend"}


@app.get("/")
def root():
    return {"message": "NS-ODAK API — bkz. /docs için Swagger arayüzü"}
