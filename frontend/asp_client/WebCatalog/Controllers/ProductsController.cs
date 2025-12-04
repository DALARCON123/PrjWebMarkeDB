using Microsoft.AspNetCore.Mvc;
using WebCatalog.Services;
using WebCatalog.Models;

namespace WebCatalog.Controllers;

public class ProductsController(IProductApi api) : Controller
{
    private const int PageSize = 10;

    // ===================== LISTE (recherche + filtres + pagination)
    public async Task<IActionResult> Index(
        string? q, double? minPrice, double? maxPrice, string? sort, int page = 1,
        CancellationToken ct = default)
    {
        var list = await api.ListAsync(ct);

        if (!string.IsNullOrWhiteSpace(q))
        {
            var s = q.Trim().ToLowerInvariant();
            list = list.Where(p =>
                (p.name ?? "").ToLowerInvariant().Contains(s) ||
                (p.description ?? "").ToLowerInvariant().Contains(s)
            ).ToList();
        }
        if (minPrice.HasValue) list = list.Where(p => p.price >= minPrice.Value).ToList();
        if (maxPrice.HasValue) list = list.Where(p => p.price <= maxPrice.Value).ToList();

        list = (sort ?? "name_asc") switch
        {
            "name_desc"  => list.OrderByDescending(p => p.name).ToList(),
            "price_asc"  => list.OrderBy(p => p.price).ToList(),
            "price_desc" => list.OrderByDescending(p => p.price).ToList(),
            _            => list.OrderBy(p => p.name).ToList(),
        };

        var total = list.Count;
        var items = list.Skip((page - 1) * PageSize).Take(PageSize).ToList();

        ViewBag.Query = q ?? "";
        ViewBag.MinPrice = minPrice;
        ViewBag.MaxPrice = maxPrice;
        ViewBag.Sort = string.IsNullOrEmpty(sort) ? "name_asc" : sort;
        ViewBag.Page = page;
        ViewBag.Total = total;
        ViewBag.PageSize = PageSize;

        return View(items);
    }

    // ===================== CRÉER
    [HttpGet]
    public IActionResult Create() => View(new ProductInput());

    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Create(ProductInput input, CancellationToken ct)
    {
        if (!ModelState.IsValid) return View(input);

        var toSend = new Product
        {
            picture = input.picture,
            name = input.name,
            description = input.description,
            price = input.price
        };

        try
        {
            await api.CreateAsync(toSend, ct);
            TempData["Success"] = "Produit créé avec succès.";
            return RedirectToAction(nameof(Index));
        }
        catch (Exception ex)
        {
            ModelState.AddModelError("", $"Impossible de créer le produit : {ex.Message}");
            return View(input);
        }
    }

    // ===================== MODIFIER
    [HttpGet]
    public async Task<IActionResult> Edit(int id, CancellationToken ct)
    {
        try
        {
            var p = await api.GetAsync(id, ct);
            return View(new ProductInput
            {
                id = p.id,
                picture = p.picture,
                name = p.name,
                description = p.description,
                price = p.price
            });
        }
        catch (Exception ex)
        {
            TempData["Error"] = $"Produit introuvable : {ex.Message}";
            return RedirectToAction(nameof(Index));
        }
    }

    [HttpPost]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> Edit(ProductInput input, CancellationToken ct)
    {
        if (!ModelState.IsValid) return View(input);

        var toSend = new Product
        {
            id = input.id,
            picture = input.picture,
            name = input.name,
            description = input.description,
            price = input.price
        };

        try
        {
            await api.UpdateAsync(input.id, toSend, ct); // PUT vers API prof
            TempData["Success"] = "Produit modifié avec succès.";
            return RedirectToAction(nameof(Index));
        }
        catch (Exception ex)
        {
            ModelState.AddModelError("", $"Impossible de modifier le produit : {ex.Message}");
            return View(input);
        }
    }

    // ===================== SUPPRIMER (confirm + POST)
    [HttpGet]
    public async Task<IActionResult> Delete(int id, CancellationToken ct)
    {
        try
        {
            var p = await api.GetAsync(id, ct);
            return View(p); // mostramos info para confirmar
        }
        catch (Exception ex)
        {
            TempData["Error"] = $"Produit introuvable : {ex.Message}";
            return RedirectToAction(nameof(Index));
        }
    }

    [HttpPost, ActionName("Delete")]
    [ValidateAntiForgeryToken]
    public async Task<IActionResult> DeleteConfirmed(int id, CancellationToken ct)
    {
        try
        {
            var ok = await api.DeleteAsync(id, ct);
            TempData["Success"] = ok ? "Produit supprimé avec succès." : "Échec de la suppression.";
        }
        catch (Exception ex)
        {
            TempData["Error"] = $"Impossible de supprimer : {ex.Message}";
        }
        return RedirectToAction(nameof(Index));
    }
}
