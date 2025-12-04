using WebCatalog.Models;

namespace WebCatalog.Services;

public interface IProductApi
{
    Task<List<Product>> ListAsync(CancellationToken ct = default);
    Task<Product> GetAsync(int id, CancellationToken ct = default);
    Task<Product> CreateAsync(Product p, CancellationToken ct = default);
    Task<Product> UpdateAsync(int id, Product p, CancellationToken ct = default);
    Task<bool> DeleteAsync(int id, CancellationToken ct = default);
}
