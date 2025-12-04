<?php
ini_set('display_errors','1');
error_reporting(E_ALL);
session_start();

require_once __DIR__ . '/../app/Api.php';
require_once __DIR__ . '/../app/helpers.php';

$api  = new Api();
$view = $_GET['view'] ?? 'list';

// CSRF simple
if (empty($_SESSION['csrf'])) { $_SESSION['csrf'] = bin2hex(random_bytes(16)); }
$csrf = $_SESSION['csrf'];

function flash(string $msg, string $type='success') {
    $_SESSION['flash'] = ['msg'=>$msg,'type'=>$type];
    header('Location: /?view=list');
    exit;
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // Validar CSRF
    if (!isset($_POST['_csrf']) || $_POST['_csrf'] !== $_SESSION['csrf']) {
        flash('Jeton CSRF invalide', 'error');
    }

    // Normalizar payload
    $payload = [
        'name'        => trim($_POST['name'] ?? ''),
        'description' => trim($_POST['description'] ?? ''),
        'price'       => (float)($_POST['price'] ?? 0),
        'picture'     => trim($_POST['picture'] ?? ''),
    ];

    if ($view === 'save-new') {
        $res = $api->createProduct($payload);
        if (!isset($res['error'])) flash('Produit créé avec succès.');
        flash('Erreur lors de la création', 'error');
    }

    if ($view === 'save-edit' && isset($_POST['id'])) {
        $id  = (int)$_POST['id'];
        $res = $api->updateProduct($id, $payload);
        if (!isset($res['error'])) flash('Produit modifié avec succès.');
        flash('Erreur lors de la modification', 'error');
    }
}

// Borrar (confirmado via GET ?view=delete&id=..&_csrf=..)
if ($view === 'delete' && isset($_GET['id'])) {
    if (!isset($_GET['_csrf']) || $_GET['_csrf'] !== $_SESSION['csrf']) {
        flash('Jeton CSRF invalide', 'error');
    }
    $id  = (int)$_GET['id'];
    $res = $api->deleteProduct($id);
    if (!isset($res['error'])) flash('Produit supprimé.');
    flash('Erreur lors de la suppression', 'error');
}

// === DETALLE ===
if ($view === 'show' && isset($_GET['id'])) {
    $product = $api->getProduct((int)$_GET['id']);
    $title = $product['name'] ?? 'Détail';
    include __DIR__ . '/../views/layout/header.php';
    include __DIR__ . '/../views/products/show.php';
    include __DIR__ . '/../views/layout/footer.php';
    exit;
}

// === FORM NOUVEAU ===
if ($view === 'new') {
    $title = 'Nouveau produit';
    $product = ['id'=>null,'name'=>'','description'=>'','price'=>'','picture'=>''];
    $mode = 'new';
    include __DIR__ . '/../views/layout/header.php';
    include __DIR__ . '/../views/products/form.php';
    include __DIR__ . '/../views/layout/footer.php';
    exit;
}

// === FORM EDITION ===
if ($view === 'edit' && isset($_GET['id'])) {
    $p = $api->getProduct((int)$_GET['id']);
    if (!$p || isset($p['error'])) { http_response_code(404); echo 'Produit introuvable'; exit; }
    $title   = 'Modifier produit';
    $product = $p;
    $mode    = 'edit';
    include __DIR__ . '/../views/layout/header.php';
    include __DIR__ . '/../views/products/form.php';
    include __DIR__ . '/../views/layout/footer.php';
    exit;
}

// === LISTA ===
$products = $api->listProducts();
$title = 'Produits disponibles';
include __DIR__ . '/../views/layout/header.php';
include __DIR__ . '/../views/products/list.php';
include __DIR__ . '/../views/layout/footer.php';
