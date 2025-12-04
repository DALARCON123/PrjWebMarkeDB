<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title><?= h($title ?? APP_NAME) ?></title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="/assets/css/styles.css">
</head>
<body>
<header class="topbar topbar--spaced">
  <div class="topbar-left">
    <div class="logo">🛍️ <?= h(APP_NAME) ?></div>
    <nav class="topnav">
      <a class="active" href="/?view=list">Boutique</a>
      <a href="#">Catalogue</a>
    </nav>
  </div>
  <div class="topbar-right">
    <form class="search" method="get" action="/">
      <input type="hidden" name="view" value="list">
      <input name="q" value="<?= h($_GET['q'] ?? '') ?>" placeholder="Rechercher...">
      <button>🔎</button>
    </form>
    <a class="btn btn-login" href="#">🔓 Se connecter</a>
  </div>
</header>

<main class="page page--spaced">
  <aside class="sidebar">
    <h4>Catégories</h4>
    <?php
      if (!isset($categories) || !is_array($categories) || !$categories) {
        $categories = ['TOUT'];
      }
      $sel = $_GET['cat'] ?? 'TOUT';
    ?>
    <ul>
      <?php foreach ($categories as $c):
            $label = is_array($c) ? ($c['name'] ?? $c['title'] ?? 'Catégorie') : $c; ?>
        <li>
          <a class="<?= $sel===$label?'active':'' ?>"
             href="/?view=list&cat=<?= urlencode($label) ?>"><?= h($label) ?></a>
        </li>
      <?php endforeach; ?>
    </ul>
  </aside>

  <section class="content content--spaced">
    <div class="content-head">
      <?php $count = (isset($products) && is_array($products)) ? count($products) : 0; ?>
      <div><strong><?= $count ?></strong> articles trouvés</div>
      <div class="order">
        Trier par
        <select>
          <option>Prix décroissant</option>
          <option>Prix croissant</option>
          <option>Nom A-Z</option>
        </select>

                <?php if (!empty($_SESSION['flash'])): 
            $f = $_SESSION['flash']; unset($_SESSION['flash']); ?>
        <div style="margin-bottom:14px;padding:10px 14px;border-radius:10px;
                    background:<?= $f['type']==='success'?'#e8fff1':'#ffe8e8' ?>;
                    color:<?= $f['type']==='success'?'#155d27':'#7a1d1d' ?>;">
            <?= h($f['msg']) ?>
        </div>
        <?php endif; ?>

      </div>
    </div>
