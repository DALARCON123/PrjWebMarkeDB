using Microsoft.AspNetCore.Mvc;
using GreenMarket.Web.Services;
using GreenMarket.Web.Models;

namespace GreenMarket.Web.Controllers
{
    public class ProductsController : Controller
    {
        private readonly ApiClient _api;
        public ProductsController(ApiClient api) => _api = api;

        // GET /Products
        [HttpGet]
        public async Task<IActionResult> Index()
        {
            var products = await _api.GetProductsAsync();
            return View(products);
        }

        // GET /Products/Create
        [HttpGet]
        public IActionResult Create()
        {
            return PartialView("_Form", new Product());
        }

        // POST /Products/Create
        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> Create(Product model)
        {
            if (!ModelState.IsValid)
                return PartialView("_Form", model);

            var ok = await _api.CreateProductAsync(model);
            if (!ok)
            {
                ModelState.AddModelError("", "Erreur lors de la création du produit.");
                return PartialView("_Form", model);
            }

            TempData["msg"] = "Produit créé avec succès.";
            return RedirectToAction(nameof(Index));
        }

        // GET /Products/Edit/5
        [HttpGet]
        public async Task<IActionResult> Edit(int id)
        {
            var item = await _api.GetProductAsync(id);
            if (item == null) return NotFound();
            return View(item);
        }

        // POST /Products/Edit
        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> Edit(Product model)
        {
            if (!ModelState.IsValid) return View(model);

            var ok = await _api.UpdateProductAsync(model);
            if (!ok)
            {
                ModelState.AddModelError("", "Erreur lors de la mise à jour.");
                return View(model);
            }

            TempData["msg"] = "Produit mis à jour.";
            return RedirectToAction(nameof(Index));
        }

        // ✅ Endpoint para Postman: PUT /Products/{id}
        // (ASP.NET recibe el PUT y lo reenvía a la API Flask)
        [HttpPut("/Products/{id:int}")]
        public async Task<IActionResult> Update(int id, [FromBody] Product model)
        {
            if (model == null) return BadRequest();

            var ok = await _api.UpdateProductAsync(id, model);
            if (!ok) return StatusCode(502, "Erreur lors de la mise à jour dans l'API Flask.");

            return Ok(new { message = "Produit mis à jour avec succès (via ASP.NET → Flask)" });
        }

        // POST /Products/Delete/5
        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> Delete(int id)
        {
            var ok = await _api.DeleteProductAsync(id);
            TempData["msg"] = ok ? "Produit supprimé." : "Erreur lors de la suppression.";
            return RedirectToAction(nameof(Index));
        }
    }
}
