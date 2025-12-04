<?php $p = $product; ?>
<div class="detail">
  <div class="detail-img"><img src="<?= h($p['picture']) ?>" alt="<?= h($p['name']) ?>"></div>
  <div class="detail-info">
    <h1><?= h($p['name']) ?></h1>
    <div class="detail-price"><?= money($p['price']) ?></div>
    <p class="detail-desc"><?= nl2br(h($p['description'])) ?></p>
    <div class="detail-actions">
      <a class="btn" href="/?view=edit&id=<?= (int)$p['id'] ?>">Modifier</a>
      <a class="btn success" href="/?view=list">Retour</a>
    </div>
  </div>
</div>
