using System.ComponentModel.DataAnnotations;

namespace WebCatalog.Models;

public class ProductInput
{
    public int id { get; set; }

    [Required(ErrorMessage = "L’URL de l’image est obligatoire.")]
    [Url(ErrorMessage = "URL invalide.")]
    public string picture { get; set; } = "";

    [Required(ErrorMessage = "Le nom est obligatoire.")]
    [StringLength(120, ErrorMessage = "Nom trop long (max 120).")]
    public string name { get; set; } = "";

    [Required(ErrorMessage = "La description est obligatoire.")]
    [StringLength(400, ErrorMessage = "Description trop longue (max 400).")]
    public string description { get; set; } = "";

    [Range(0, double.MaxValue, ErrorMessage = "Le prix doit être positif.")]
    public double price { get; set; }
}
