<?php
// HW_CLAUDE_TEMPLATE_PANEL_v1: проверка ссылок на границе панели.
function hwPanelValidUrl(string $url, string $kind = 'link'): bool
{
    if ($url === '' || preg_match('/[\x00-\x20\x7f\\\\]/', $url)) {
        return false;
    }
    if ($kind === 'link' && ($url === '#' || preg_match('~^/(?!/)~', $url))) {
        return true;
    }
    if (!preg_match('~^https?://~i', $url) || filter_var($url, FILTER_VALIDATE_URL) === false) {
        return false;
    }
    $parts = parse_url($url);
    if (!is_array($parts) || isset($parts['user']) || isset($parts['pass'])) {
        return false;
    }
    if ($kind === 'link') {
        return true;
    }
    if ($kind !== 'map' || strtolower($parts['scheme']) !== 'https' || isset($parts['port'])) {
        return false;
    }
    /* Карта: только окно виджета Яндекс Карт, прочие страницы Яндекса — нет. */
    $host = strtolower($parts['host']);
    $path = $parts['path'] ?? '';
    if (strpos($path, '/.') !== false || strpos($path, '%') !== false) { /* «..» и закодированные %2e%2e, %2f */
        return false;
    }
    /* Только окно карты (iframe) из «Поделиться → Встроить карту». Конструктор
       api-maps.yandex.ru/services/constructor/ — скрипт, в iframe не работает: отказ. */
    return in_array($host, ['yandex.ru', 'yandex.com'], true) && strpos($path, '/map-widget/v1/') === 0;
}
