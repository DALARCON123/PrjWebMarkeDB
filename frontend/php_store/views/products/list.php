<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
  <div></div>
  <a class="btn info" href="/?view=new">+ Ajouter un produit</a>
</div>

<div class="cards">
  <?php if (empty($products)): ?>
    <div class="empty">Aucun produit à afficher.</div>
  <?php else: ?>
    <?php foreach ($products as $p): ?>
      <?php
        $id   = (int)($p['id'] ?? 0);
        $name = $p['name'] ?? 'Produit';
        $img  = $p['picture'] ?? 'https://picsum.photos/seed/'.($id?:rand(1,9999)).'/640/420';
        $price= $p['price'] ?? null;
        $desc = $p['description'] ?? '';
      ?>
      <article class="card">
        <div class="card-img"><img src="<?= h($img) ?>" alt="<?= h($name) ?>"></div>
        <div class="card-body">
          <?php if ($price!==null): ?><div class="price"><?= money($price) ?></div><?php endif; ?>
          <h3 class="title"><?= h($name) ?></h3>
          <p class="desc"><?= h(mb_strimwidth($desc,0,90,'…')) ?></p>
        </div>
        <div class="card-actions">
          <a class="btn info" href="/?view=show&id=<?= $id ?>">Détails</a>
          <a class="btn"      href="/?view=edit&id=<?= $id ?>">Modifier</a>
          <a class="btn"      href="/?view=delete&id=<?= $id ?>&amp;_csrf=<?= h($csrf) ?>"
             onclick="return confirm('Supprimer ce produit ?');">Supprimer</a>
        </div>
      </article>
    <?php endforeach; ?>
  <?php endif; ?>
</div>
