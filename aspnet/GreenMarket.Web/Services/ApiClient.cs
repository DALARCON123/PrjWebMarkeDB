using System.Net.Http.Json;
using GreenMarket.Web.Models;
using Microsoft.Extensions.Configuration;

namespace GreenMarket.Web.Services
{
    public class ApiClient
    {
        private readonly HttpClient _httpClient;
        private readonly string _baseUrl;

        public ApiClient(HttpClient httpClient, IConfiguration configuration)
        {
            _httpClient = httpClient;
            _baseUrl = configuration["ApiSettings:BaseUrl"] ?? "http://localhost:3015";
        }

        public async Task<List<Product>> GetProductsAsync()
            => await _httpClient.GetFromJsonAsync<List<Product>>($"{_baseUrl}/products") ?? new();

        public async Task<bool> CreateProductAsync(Product p)
        {
            var resp = await _httpClient.PostAsJsonAsync($"{_baseUrl}/products", p);
            return resp.IsSuccessStatusCode;
        }

        public async Task<Product?> GetProductAsync(int id)
        {
            try { return await _httpClient.GetFromJsonAsync<Product>($"{_baseUrl}/products/{id}"); }
            catch { return null; }
        }

        // Usado por el formulario (POST Edit)
        public async Task<bool> UpdateProductAsync(Product p)
        {
            var resp = await _httpClient.PutAsJsonAsync($"{_baseUrl}/products/{p.id}", p);
            return resp.IsSuccessStatusCode;
        }

        // Usado por Postman (PUT /Products/{id})
        public async Task<bool> UpdateProductAsync(int id, Product p)
        {
            var resp = await _httpClient.PutAsJsonAsync($"{_baseUrl}/products/{id}", p);
            return resp.IsSuccessStatusCode;
        }

        public async Task<bool> DeleteProductAsync(int id)
        {
            var resp = await _httpClient.DeleteAsync($"{_baseUrl}/products/{id}");
            return resp.IsSuccessStatusCode;
        }
    }
}
