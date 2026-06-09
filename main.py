from fastapi import FastAPI
from shop_app.api import users, category, auth
from shop_app.admin.setup import setup_admin
import uvicorn

app = FastAPI(title='Store_app')

app.include_router(users.user_router)
app.include_router(category.category_router)
app.include_router(auth.auth_router)

setup_admin(app)

if __name__ == 'main':
    uvicorn.run('main:app', host="127.0.0.1", port=8080, reload=True)