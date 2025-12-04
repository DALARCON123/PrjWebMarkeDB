<?php
require_once dirname(__DIR__) . '/config.php';

class Api {
    private string $base;
    private int $timeout;

    public function __construct() {
        $this->base = rtrim(API_BASE, '/');
        $this->timeout = API_TIMEOUT;
    }

    private function req(string $method, string $path, array $query = [], ?array $json = null): array {
        $url = $this->base . '/' . ltrim($path, '/');
        if ($query) $url .= '?' . http_build_query($query);

        $ch = curl_init($url);
        $headers = ['Accept: application/json'];
        $opts = [
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT => $this->timeout,
            CURLOPT_CUSTOMREQUEST => strtoupper($method),
            CURLOPT_HTTPHEADER => $headers,
        ];
        if ($json !== null) {
            $payload = json_encode($json, JSON_UNESCAPED_UNICODE);
            $headers[] = 'Content-Type: application/json';
            $opts[CURLOPT_POSTFIELDS] = $payload;
            $opts[CURLOPT_HTTPHEADER] = $headers;
        }

        curl_setopt_array($ch, $opts);
        $raw = curl_exec($ch);
        $err = curl_error($ch);
        $status = curl_getinfo($ch, CURLINFO_HTTP_CODE) ?: 0;
        curl_close($ch);

        if ($err || $status >= 400 || $raw === false || $raw === null) {
            return ['error'=>true,'status'=>$status,'message'=>$err ?: "HTTP $status",'raw'=>$raw];
        }
        $data = json_decode($raw, true);
        return is_array($data) ? $data : ['error'=>true,'status'=>$status,'message'=>'JSON invalide'];
    }

    // === Produits (lectures) ===
    public function listProducts(): array {
        return $this->req('GET', 'products');
    }

    public function getProduct(int $id): array {
        return $this->req('GET', "products/{$id}");
    }

    // === Produits (écriture) ===
    // Campos esperados por tu API Flask: name, description, price, picture
    public function createProduct(array $p): array {
        return $this->req('POST', 'products', [], $p);
    }

    public function updateProduct(int $id, array $p): array {
        return $this->req('PUT', "products/{$id}", [], $p);
    }

    public function deleteProduct(int $id): array {
        return $this->req('DELETE', "products/{$id}");
    }
}
