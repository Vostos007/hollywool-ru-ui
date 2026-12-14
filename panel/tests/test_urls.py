"""Контракт проверки ссылок панели без подключения Bitrix."""
import json
import subprocess
from pathlib import Path

import pytest

MODULE = Path(__file__).resolve().parents[1] / "src/local/php_interface/hw_template_panel/urls.php"


def validate(value, kind="link"):
    code = "require $argv[1]; echo json_encode(hwPanelValidUrl($argv[2], $argv[3]));"
    result = subprocess.run(["php", "-r", code, str(MODULE), value, kind], capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


@pytest.mark.parametrize("url", ["#", "/company/", "https://example.org/a?b=1", "http://example.org"])
def test_valid_links(url):
    assert validate(url)


@pytest.mark.parametrize("url", ["javascript:alert(1)", "data:text/html,hi", "//evil.example", " https://example.org", "https://example.org/a b", "https://", "/\\evil.example", "/\nevil", "tel:+79952228141", "mailto:a@b.example"])
def test_invalid_links(url):
    assert not validate(url)


@pytest.mark.parametrize("url", ["https://yandex.ru/map-widget/v1/?z=16"])  # остальное — test_review_r1, п.8
def test_yandex_maps(url):
    assert validate(url, "map")


@pytest.mark.parametrize("url", ["http://yandex.ru/", "https://yandex.ru.evil.example/", "https://evil.example/yandex.ru", "//yandex.ru/", "https://user@yandex.ru/map-widget/", "https://yandex.ru:8443/map-widget/", "#"])
def test_other_maps_rejected(url):
    assert not validate(url, "map")
