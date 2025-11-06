<?php
require_once __DIR__ . '/../config.php';

function api_get(string $path) {
    $ch = curl_init(API_BASE . $path);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_HTTPHEADER => ['Accept: application/json']
    ]);
    $resp = curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    return [$code, $resp];
}

function api_send(string $method, string $path, array $data = []) {
    $ch = curl_init(API_BASE . $path);
    $payload = json_encode($data, JSON_UNESCAPED_UNICODE);
    curl_setopt_array($ch, [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_CUSTOMREQUEST => strtoupper($method),
        CURLOPT_POSTFIELDS => $payload,
        CURLOPT_HTTPHEADER => [
            'Accept: application/json',
            'Content-Type: application/json',
            'Content-Length: ' . strlen($payload)
        ]
    ]);
    $resp = curl_exec($ch);
    $code = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    curl_close($ch);
    return [$code, $resp];
}

/** CRUD específicas */
function products_all(): array {
    [$code, $body] = api_get('/products');
    return $code === 200 ? json_decode($body, true) : [];
}

function product_get(int $id): ?array {
    [$code, $body] = api_get('/products/' . $id);
    return $code === 200 ? json_decode($body, true) : null;
}

function product_create(array $p): bool {
    [$code, $_] = api_send('POST', '/products', $p);
    return $code >= 200 && $code < 300;
}

function product_update(int $id, array $p): bool {
    $p['id'] = $id; // por si la API lo requiere en body
    [$code, $_] = api_send('PUT', '/products/' . $id, $p);
    return $code >= 200 && $code < 300;
}

function product_delete(int $id): bool {
    [$code, $_] = api_send('DELETE', '/products/' . $id);
    return $code >= 200 && $code < 300;
}

// Cambia a "http://localhost:5000" si prefieres