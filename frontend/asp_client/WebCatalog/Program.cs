using WebCatalog.Services;

var builder = WebApplication.CreateBuilder(args);

// ================================
// 1️⃣ MVC + Razor
// ================================
builder.Services.AddControllersWithViews();

// ================================
// 2️⃣ Leer la URL base del backend Flask
// ================================
var baseUrl = builder.Configuration["FlaskApi:BaseUrl"] ?? "http://127.0.0.1:5000";

// ================================
// 3️⃣ HttpClient tipado para ProductApi
// ================================
builder.Services.AddHttpClient<IProductApi, ProductApi>(client =>
{
    client.BaseAddress = new Uri(baseUrl);
    client.Timeout = TimeSpan.FromSeconds(8);
});

// ================================
// 4️⃣ Habilitar CORS (para comunicación con Flask)
// ================================
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowFlask", policy =>
        policy.WithOrigins("http://127.0.0.1:5000", "http://localhost:5000")
              .AllowAnyHeader()
              .AllowAnyMethod());
});

var app = builder.Build();

// ================================
// 5 Configuración del entorno
// ================================
if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Home/Error");
    app.UseHsts();
}

// ================================
// 6️⃣ Middleware de ASP.NET Core
// ================================
app.UseHttpsRedirection();
app.UseStaticFiles();

app.UseRouting();

// 🔹 Activar la política CORS ANTES de Authorization
app.UseCors("AllowFlask");

app.UseAuthorization();

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Products}/{action=Index}/{id?}");

app.Run();
