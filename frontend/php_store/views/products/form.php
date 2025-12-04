<?php
$isEdit = ($mode === 'edit');
$action = $isEdit ? '/?view=save-edit' : '/?view=save-new';
?>
<form action="<?= $action ?>" method="post" style="max-width:860px;">
  <input type="hidden" name="_csrf" value="<?= h($csrf) ?>">
  <?php if ($isEdit): ?>
    <input type="hidden" name="id" value="<?= (int)$product['id'] ?>">
  <?php endif; ?>

  <div class="detail" style="grid-template-columns:1fr 1fr;">
    <div class="detail-img" style="padding:10px;background:#f1f5f9;">
      <img id="preview" src="<?= h($product['picture'] ?? 'https://picsum.photos/seed/new/900/600') ?>" alt=""
           style="width:100%;height:auto;object-fit:cover;border-radius:12px;">
    </div>
    <div class="detail-info">
      <h1 style="margin-top:0;"><?= $isEdit ? 'Modifier produit' : 'Nouveau produit' ?></h1>

      <label>Nom</label>
      <input name="name" required value="<?= h($product['name'] ?? '') ?>" style="width:100%;padding:10px;border-radius:10px;border:1px solid #e5e7eb;margin:6px 0 12px;">

      <label>Description</label>
      <textarea name="description" rows="4" style="width:100%;padding:10px;border-radius:10px;border:1px solid #e5e7eb;margin:6px 0 12px;"><?= h($product['description'] ?? '') ?></textarea>

      <label>Prix</label>
      <input type="number" step="0.01" min="0" name="price" required value="<?= h((string)($product['price'] ?? '')) ?>" style="width:100%;padding:10px;border-radius:10px;border:1px solid #e5e7eb;margin:6px 0 12px;">

      <label>Image (URL)</label>
      <input name="picture" value="<?= h($product['picture'] ?? '') ?>" oninput="document.getElementById('preview').src=this.value||'https://picsum.photos/seed/new/900/600'"
             style="width:100%;padding:10px;border-radius:10px;border:1px solid #e5e7eb;margin:6px 0 12px;">

      <div class="detail-actions">
        <button class="btn success big" type="submit"><?= $isEdit?'Enregistrer':'Créer' ?></button>
        <a class="btn" href="/?view=list">Annuler</a>
      </div>
    </div>
  </div>
</form>
