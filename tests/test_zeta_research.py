import sys
sys.path.insert(0, '.')
sys.path.insert(0, 'tests/stubs')
from unittest.mock import patch

import requests
from zeta_research import should_research, search_sources

assert not should_research('Merhaba Zeta')
assert should_research('EKG sinyali nasıl işlenir?')
assert should_research('2026 yılında güncel Anthropic model kimlikleri nelerdir?')
assert should_research('Uyku hijyeni konusunda bilimsel kaynakları karşılaştır.')

class FakeResponse:
    ok = True
    def json(self):
        return {'web': {'results': [
            {'title': 'Kaynak A', 'url': 'https://example.com/a', 'description': '<strong>Güvenilir</strong> kısa özet', 'age': '2 gün önce'},
            {'title': 'Geçersiz URL', 'url': 'javascript:alert(1)', 'description': 'atılmalı'},
        ]}}

with patch('zeta_research.secret', side_effect=lambda name: 'fake-key' if name == 'BRAVE_SEARCH_API_KEY' else ''), \
     patch('zeta_research.requests.get', return_value=FakeResponse()) as get:
    rows, message = search_sources('EKG sinyali nasıl işlenir?')
    assert len(rows) == 1 and rows[0]['url'] == 'https://example.com/a'
    assert '<strong>' not in rows[0]['snippet'] and '1 kaynak' in message
    assert get.call_args.kwargs['headers']['X-Subscription-Token'] == 'fake-key'

with patch('zeta_research.secret', return_value=''):
    rows, message = search_sources('güncel bilimsel araştırma')
    assert not rows and 'tanımlanmamış' in message

with patch('zeta_research.secret', side_effect=lambda name: 'fake-key' if name == 'BRAVE_SEARCH_API_KEY' else ''), \
     patch('zeta_research.requests.get', side_effect=requests.Timeout()):
    rows, message = search_sources('en yeni EKG standardı nedir?')
    assert not rows and 'zaman aşımına' in message

print('Zeta otomatik araştırma / kaynak temizleme / fallback: OK')
