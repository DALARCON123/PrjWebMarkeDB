<?php $title = 'Modifier produit - GreenMarket'; require __DIR__ . '/../partials/header.php'; ?>

<h2 class="mb-4">Modifier produit</h2>

<form method="post" action="/index.php?action=update" class="card p-3 shadow-sm">
  <input type="hidden" name="id" value="<?= (int)$item['id'] ?>">

  <div class="mb-3">
    <label class="form-label">Nom</label>
    <input name="name" class="form-control" value="<?= htmlspecialchars($item['name']) ?>" required>
  </div>

  <div class="mb-3">
    <label class="form-label">Description</label>
    <textarea name="description" rows="3" class="form-control"><?= htmlspecialchars($item['description'] ?? '') ?></textarea>
  </div>

  <div class="mb-3">
    <label class="form-label">Prix</label>
    <input name="price" type="number" step="0.01" class="form-control" value="<?= htmlspecialchars($item['price']) ?>" required>
  </div>

  <div class="mb-3">
    <label class="form-label">Image (URL)</label>
    <input name="picture" class="form-control" value="<?= htmlspecialchars($item['picture'] ?? '') ?>">
  </div>

  <div class="d-flex gap-2">
    <button type="submit" class="btn btn-primary">Enregistrer</button>
    <a href="/index.php" class="btn btn-secondary">Retour</a>
  </div>
</form>

<?php require __DIR__ . '/../partials/footer.php'; ?>
