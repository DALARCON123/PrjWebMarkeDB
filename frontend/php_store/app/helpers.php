<?php
function h(?string $s): string { return htmlspecialchars($s ?? '', ENT_QUOTES, 'UTF-8'); }
function money($n, $sign = '$'): string { return $sign . number_format((float)$n, 2); }

// Normaliza un payload cualquiera a una lista PHP de productos
function normalize_list(array $payload): array {
    if (isset($payload['data']) && is_array($payload['data']))    return $payload['data'];
    if (isset($payload['results']) && is_array($payload['results'])) return $payload['results'];
    if (isset($payload['items']) && is_array($payload['items']))  return $payload['items'];
    // Si ya es lista:
    if (array_is_list($payload)) return $payload;
    return [];
}
