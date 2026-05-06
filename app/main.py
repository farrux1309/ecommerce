from fastapi import FastAPI
from app.routers import auth, products, users, categories, tags, orders # Routerlaringiz

app = FastAPI(title="Ecommerce API") # Aynan shu qator "app" deb nomlanishi shart

# Routerlarni ulash
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(products.router, prefix="/products", tags=["Products"])
# ... qolgan routerlar

@app.get("/")
async def root():
    return {"message": "Ecommerce API ishlamoqda!"}