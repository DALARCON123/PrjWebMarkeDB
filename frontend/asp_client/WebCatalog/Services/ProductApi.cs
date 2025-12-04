using System.Net;
using System.Net.Http.Json;
using WebCatalog.Models;

namespace WebCatalog.Services
{
    public class ProductApi : IProductApi
    {
        private readonly HttpClient _http;

        public ProductApi(HttpClient http) => _http = http;

        public async Task<List<Product>> ListAsync(CancellationToken ct = default)
            => await _http.GetFromJsonAsync<List<Product>>("/products", cancellationToken: ct)
               ?? new List<Product>();

        public async Task<Product> GetAsync(int id, CancellationToken ct = default)
        {
            var resp = await _http.GetAsync($"/products/{id}", ct);
            var body = await resp.Content.ReadAsStringAsync(ct);
            if (!resp.IsSuccessStatusCode)
                throw new HttpRequestException($"GET /products/{id} → {(int)resp.StatusCode} {resp.ReasonPhrase}. Body: {body}");
            return (await resp.Content.ReadFromJsonAsync<Product>(cancellationToken: ct))!;
        }

        // ============ VALIDACIONES ============

        private static bool LooksLikeDirectImage(string? url)
        {
            if (string.IsNullOrWhiteSpace(url)) return false;
            if (!Uri.TryCreate(url, UriKind.Absolute, out var uri)) return false;

            var host = uri.Host.ToLowerInvariant();
            var path = uri.AbsolutePath.ToLowerInvariant();
            var full = uri.AbsoluteUri.ToLowerInvariant();

            // Bloquear enlaces de búsqueda/redirecciones
            if (full.Contains("google.com/url")) return false;
            if (full.Contains("bing.com/images")) return false;

            // Hosts que sirven imagen directa sin extensión
            if (host.Contains("picsum.photos")) return true;
            if (host.Contains("unsplash.com")) return true;
            if (host.Contains("images.unsplash.com")) return true;

            // Extensiones clásicas
            return path.EndsWith(".jpg") || path.EndsWith(".jpeg") ||
                   path.EndsWith(".png") || path.EndsWith(".webp");
        }

        private static void GuardProduct(Product p)
        {
            if (string.IsNullOrWhiteSpace(p.name))
                throw new ArgumentException("Le nom est obligatoire.");
            if (string.IsNullOrWhiteSpace(p.description))
                throw new ArgumentException("La description est obligatoire.");
            if (p.price < 0)
                throw new ArgumentException("Le prix doit être positif.");
            if (!LooksLikeDirectImage(p.picture))
                throw new ArgumentException("L’image doit être une URL d’image (directe ou de Picsum/Unsplash). Évitez les liens de recherche.");
        }

        private static void GuardDuplicates(IEnumerable<Product> all, Product candidate, bool excludeSelf)
        {
            bool nameClash = all.Any(x =>
                (!excludeSelf || x.id != candidate.id) &&
                string.Equals(x.name?.Trim(), candidate.name?.Trim(), StringComparison.OrdinalIgnoreCase));

            bool picClash = all.Any(x =>
                (!excludeSelf || x.id != candidate.id) &&
                string.Equals(x.picture?.Trim(), candidate.picture?.Trim(), StringComparison.OrdinalIgnoreCase));

            if (nameClash) throw new ArgumentException("Un produit avec ce nom existe déjà.");
            if (picClash)  throw new ArgumentException("Cette URL d’image est déjà utilisée par un autre produit.");
        }

        // ============ CRUD ============

        public async Task<Product> CreateAsync(Product p, CancellationToken ct = default)
        {
            GuardProduct(p);
            var all = await ListAsync(ct);
            GuardDuplicates(all, p, excludeSelf: false);

            // Importante: no enviar id en el body
            var payload = new {
                name = p.name,
                description = p.description,
                price = p.price,
                picture = p.picture
            };

            var resp = await _http.PostAsJsonAsync("/products", payload, ct);
            var body = await resp.Content.ReadAsStringAsync(ct);
            if (!resp.IsSuccessStatusCode)
                throw new HttpRequestException($"POST /products → {(int)resp.StatusCode} {resp.ReasonPhrase}. Body: {body}");
            return (await resp.Content.ReadFromJsonAsync<Product>(cancellationToken: ct))!;
        }

        public async Task<Product> UpdateAsync(int id, Product p, CancellationToken ct = default)
        {
            GuardProduct(p);
            // Validación de duplicados sin contar el propio id
            var all = await ListAsync(ct);
            p.id = id;
            GuardDuplicates(all, p, excludeSelf: true);

            // IMPORTANTE: muchas APIs Flask fallan si mandas id en el body.
            // Enviamos SOLO los campos editables:
            var payload = new {
                name = p.name,
                description = p.description,
                price = p.price,
                picture = p.picture
            };

            var resp = await _http.PutAsJsonAsync($"/products/{id}", payload, ct);
            var body = await resp.Content.ReadAsStringAsync(ct);
            if (!resp.IsSuccessStatusCode)
                throw new HttpRequestException($"PUT /products/{id} → {(int)resp.StatusCode} {resp.ReasonPhrase}. Body: {body}");
            return (await resp.Content.ReadFromJsonAsync<Product>(cancellationToken: ct))!;
        }

        public async Task<bool> DeleteAsync(int id, CancellationToken ct = default)
        {
            var resp = await _http.DeleteAsync($"/products/{id}", ct);
            if (resp.StatusCode == HttpStatusCode.NoContent) return true;
            var body = await resp.Content.ReadAsStringAsync(ct);
            if (!resp.IsSuccessStatusCode)
                throw new HttpRequestException($"DELETE /products/{id} → {(int)resp.StatusCode} {resp.ReasonPhrase}. Body: {body}");
            return true;
        }
    }
}
