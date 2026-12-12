"""Zeta için isteğe bağlı değil, niyete göre otomatik çalışan kaynak araştırma katmanı.

Araştırma sorgusu yalnızca kullanıcının sorusundan üretilir. EKG örnekleri, oturum token'ları
ve kişi kimliği arama sağlayıcısına gönderilmez.
"""
from __future__ import annotations

import re
from typing import Any

import requests

from config import secret

_RESEARCH_TERMS = re.compile(
    r"\b(güncel|günümüzde|bugün|dün|yarın|şu an|son durum|en son|en yeni|202[5-9]|203\d|"
    r"fiyat|ücret|yasa|kanun|yönetmelik|mevzuat|standart|sürüm|versiyon|model id|"
    r"kaynak|kanıt|bilimsel|araştırma|makale|literatür|karşılaştır|kıyasla|derinlemesine|"
    r"nasıl çalışır|nedir|ne işe yarar|kimdir|hangi teknoloji|gelişme|haber|trend)\b",
    re.IGNORECASE,
)
_NO_RESEARCH = re.compile(r"^(merhaba|selam|günaydın|iyi akşamlar|iyi geceler|teşekkürler|sağ ol|sen kimsin|kendini tanıt)[!.? ]*$", re.I)


def should_research(question: str) -> bool:
    """Güncellik, bilimsel doğrulama veya açıklama isteyen sorularda otomatik arama kararı."""
    text = (question or "").strip()
    if len(text) < 12 or _NO_RESEARCH.match(text):
        return False
    if _RESEARCH_TERMS.search(text):
        return True
    # Normal bilgi sorularında da arama yap; selamlaşma ve kısa komutlar hariç.
    question_like = "?" in text or bool(re.search(r"\b(nedir|nasıl|neden|niçin|hangi|kim|kaç|anlat|açıkla|özetle|karşılaştır)\b", text, re.I))
    return question_like and len(text.split()) >= 4


def _clean(value: Any, limit: int = 700) -> str:
    value = re.sub(r"<[^>]*>", " ", str(value or ""))
    return re.sub(r"\s+", " ", value).strip()[:limit]


def _brave_search(query: str, api_key: str, max_results: int) -> list[dict]:
    response = requests.get(
        "https://api.search.brave.com/res/v1/web/search",
        params={"q": query[:500], "count": max_results, "country": "TR", "search_lang": "tr", "ui_lang": "tr-TR", "safesearch": "moderate"},
        headers={"X-Subscription-Token": api_key, "Accept": "application/json"},
        timeout=(5, 12),
    )
    if not response.ok:
        raise RuntimeError(f"Arama sağlayıcısı HTTP {response.status_code} yanıtı verdi.")
    rows = response.json().get("web", {}).get("results", [])
    results = []
    for row in rows[:max_results]:
        url = str(row.get("url") or "")
        if not url.startswith(("https://", "http://")):
            continue
        results.append({
            "title": _clean(row.get("title"), 180),
            "url": url,
            "snippet": _clean(row.get("description"), 650),
            "published": _clean(row.get("age") or row.get("page_age"), 80),
            "provider": "Brave Search",
        })
    return results


def _tavily_search(query: str, api_key: str, max_results: int) -> list[dict]:
    response = requests.post(
        "https://api.tavily.com/search",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={"query": query[:500], "topic": "general", "search_depth": "basic", "max_results": max_results, "include_answer": False},
        timeout=(5, 15),
    )
    if not response.ok:
        raise RuntimeError(f"Arama sağlayıcısı HTTP {response.status_code} yanıtı verdi.")
    rows = response.json().get("results", [])
    results = []
    for row in rows[:max_results]:
        url = str(row.get("url") or "")
        if not url.startswith(("https://", "http://")):
            continue
        results.append({
            "title": _clean(row.get("title"), 180),
            "url": url,
            "snippet": _clean(row.get("content"), 650),
            "published": _clean(row.get("published_date"), 80),
            "provider": "Tavily",
        })
    return results


def search_sources(question: str, max_results: int = 5) -> tuple[list[dict], str]:
    """Kaynakları döndürür; API/kota/ağ sorunları uygulama çökmesine neden olmaz."""
    query = _clean(question, 500)
    if not query:
        return [], "Araştırma sorgusu boş."
    brave_key = secret("BRAVE_SEARCH_API_KEY")
    tavily_key = secret("TAVILY_API_KEY")
    if not brave_key and not tavily_key:
        return [], "Canlı kaynak taraması için BRAVE_SEARCH_API_KEY veya TAVILY_API_KEY tanımlanmamış."
    try:
        if brave_key:
            results = _brave_search(query, brave_key, max(1, min(8, max_results)))
        else:
            results = _tavily_search(query, tavily_key, max(1, min(8, max_results)))
        return results, (f"{len(results)} kaynak bulundu." if results else "Arama tamamlandı ancak kullanılabilir kaynak bulunamadı.")
    except requests.Timeout:
        return [], "Kaynak araması zaman aşımına uğradı; Zeta kaynak araması olmadan yanıt hazırlayacak."
    except requests.RequestException:
        return [], "Kaynak aramasına ulaşılamadı; bağlantıyı kontrol edin."
    except (ValueError, KeyError, RuntimeError):
        return [], "Kaynak araması sağlayıcı hatası verdi; güvenli yedek yanıt kullanılacak."
    except Exception:
        return [], "Kaynak araması beklenmeyen bir hatayla tamamlanamadı."
