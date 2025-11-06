<?php $title = 'Produits - GreenMarket'; require __DIR__ . '/../partials/header.php'; ?>

<?php if (!empty($_GET['msg'])): ?>
  <div class="alert alert-info"><?= htmlspecialchars($_GET['msg']) ?></div>
<?php endif; ?>

<div class="d-flex align-items-center justify-content-between mb-3">
  <h2 class="m-0">Produits</h2>
  <div class="d-flex gap-2">
    <button class="btn btn-success" data-bs-toggle="modal" data-bs-target="#createModal">
      Nouveau produit
    </button>
  </div>
</div>

<div class="row g-3">
  <?php foreach ($products as $p): ?>
    <div class="col-12 col-sm-6 col-md-4 col-lg-3">
      <div class="card h-100 shadow-sm">
        <img class="card-img-top" src="<?= htmlspecialchars($p['picture'] ?: 'https://via.placeholder.com/600x400?text=GreenMarket') ?>" alt="<?= htmlspecialchars($p['name']) ?>">
        <div class="card-body">
          <h5 class="card-title"><?= htmlspecialchars($p['name']) ?></h5>
          <p class="card-text small text-muted"><?= htmlspecialchars($p['description'] ?? '') ?></p>
          <div class="fw-bold">
            <?= isset($p['price']) ? '$' . number_format((float)$p['price'], 2) : '' ?>
          </div>
        </div>
        <div class="card-footer bg-white border-0 d-flex gap-2">
          <a class="btn btn-sm btn-primary" href="/index.php?action=edit&id=<?= (int)$p['id'] ?>">Éditer</a>

          <form method="post" action="/index.php?action=delete" onsubmit="return confirm('Supprimer ce produit ?');" class="d-inline">
            <input type="hidden" name="id" value="<?= (int)$p['id'] ?>">
            <button type="submit" class="btn btn-sm btn-danger">Supprimer</button>
          </form>
        </div>
      </div>
    </div>
  <?php endforeach; ?>
</div>

<!-- Modal Création -->
<div class="modal fade" id="createModal" tabindex="-1" aria-hidden="true">
  <div class="modal-dialog modal-dialog-centered">
    <div class="modal-content">
      <form method="post" action="/index.php?action=create">
        <div class="modal-header">
          <h5 class="modal-title">Nouveau produit</h5>
          <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
        </div>
        <div class="modal-body">
          <div class="mb-3">
            <label class="form-label">Nom</label>
            <input name="name" class="form-control" required>
          </div>
          <div class="mb-3">
            <label class="form-label">Description</label>
            <textarea name="description" rows="3" class="form-control"></textarea>
          </div>
          <div class="mb-3">
            <label class="form-label">Prix</label>
            <input name="price" type="number" step="0.01" class="form-control" required>
          </div>
          <div class="mb-3">
            <label class="form-label">Image (URL)</label>
            <input name="picture" class="form-control" placeholder="https://...">
          </div>
        </div>
        <div class="modal-footer">
          <button class="btn btn-success" type="submit">Enregistrer</button>
          <button class="btn btn-secondary" type="button" data-bs-dismiss="modal">Annuler</button>
        </div>
      </form>
    </div>
  </div>
</div>

<?php require __DIR__ . '/../partials/footer.php'; ?>
