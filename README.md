# NS-ODAK

**NSosyal İnovasyon Yarışması 2026 — Sosyal Yapay Zeka Teması**
**Takım:** AdaSosyal | **Takım ID:** 1004021 | **Başvuru ID:** 5393792

NS-ODAK, NSosyal platformunda tüketilen sosyal medya içeriğini pasif tüketimden
aktif ve kalıcı öğrenmeye dönüştüren bir yapay zekâ destekli öğrenme katmanıdır.

## Proje Bileşenleri

| Bileşen | Klasör | Durum |
|---|---|---|
| Backend API (FastAPI) | `backend/` | 🚧 Prototip geliştirme aşamasında |
| İçerik Sınıflandırma (NLP) | `backend/app/services/` | 🚧 Planlama tamamlandı |
| Mikro-Quiz Üretim Motoru (RAG) | `backend/app/services/` | 🚧 Planlama tamamlandı |
| Android İstemci | `mobile-android/` | 🚧 İskelet oluşturuldu |
| Sistem/Veri Akış Diyagramları | `docs/diagrams/` | ✅ Tamamlandı |

## Mimari

Detaylı mimari için bkz. [Teknik Rapor](./docs/NS-ODAK_Teknik_Rapor.pdf) Bölüm 3.1
ve `docs/diagrams/` klasöründeki şema görselleri.

## Geliştirme Ortamı Kurulumu

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Dallanma Stratejisi

- `main`: kararlı, teslim edilecek sürüm
- `develop`: aktif geliştirme entegrasyon dalı
- `feature/*`: her özellik ayrı dalda geliştirilir, PR ile `develop`'a birleştirilir

## Lisans

Bu proje NSosyal İnovasyon Yarışması 2026 kapsamında geliştirilmektedir.
