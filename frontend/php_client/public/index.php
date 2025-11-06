<?php
require_once __DIR__ . '/../api/client.php';

$action = $_GET['action'] ?? 'list';

if ($action === 'create' && $_SERVER['REQUEST_METHOD'] === 'POST') {
    $p = [
        'name'        => trim($_POST['name'] ?? ''),
        'description' => trim($_POST['description'] ?? ''),
        'price'       => (float)($_POST['price'] ?? 0),
        'picture'     => trim($_POST['picture'] ?? '')
    ];
    $ok = product_create($p);
    header('Location: /index.php?msg=' . urlencode($ok ? 'Produit créé.' : 'Erreur de création.'));
    exit;
}

if ($action === 'edit') {
    $id = (int)($_GET['id'] ?? 0);
    $item = product_get($id);
    if (!$item) {
        header('Location: /index.php?msg=' . urlencode('Produit introuvable.'));
        exit;
    }
    $products = []; // no se usa aquí
    require __DIR__ . '/../views/edit.php';
    exit;
}

if ($action === 'update' && $_SERVER['REQUEST_METHOD'] === 'POST') {
    $id = (int)($_POST['id'] ?? 0);
    $p = [
        'name'        => trim($_POST['name'] ?? ''),
        'description' => trim($_POST['description'] ?? ''),
        'price'       => (float)($_POST['price'] ?? 0),
        'picture'     => trim($_POST['picture'] ?? '')
    ];
    $ok = product_update($id, $p);
    header('Location: /index.php?msg=' . urlencode($ok ? 'Produit mis à jour.' : 'Erreur de mise à jour.'));
    exit;
}

if ($action === 'delete' && $_SERVER['REQUEST_METHOD'] === 'POST') {
    $id = (int)($_POST['id'] ?? 0);
    $ok = product_delete($id);
    header('Location: /index.php?msg=' . urlencode($ok ? 'Produit supprimé.' : 'Erreur de suppression.'));
    exit;
}

// acción por defecto: listar
$products = products_all();
require __DIR__ . '/../views/list.php';
