namespace GreenMarket.Web.Models
{
    public class Product
    {
        public int id { get; set; }
        public string picture { get; set; } = string.Empty;   // <-- API usa 'picture'
        public string name { get; set; } = string.Empty;
        public string description { get; set; } = string.Empty;
        public decimal price { get; set; }
    }
}

