from fastapi import APIRouter

order_router = APIRouter(prefix ='/pedidos', tags = ['pedidos'])

@order_router.get("/")
async def pedidos():
    pix = 10000
    return {"valor enviado para": pix }
    #return {"mensagem:" "pix realizado"}