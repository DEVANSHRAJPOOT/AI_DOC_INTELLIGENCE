from fastapi import FastAPI
from api.routes.deals import router as deals_router
from api.routes.sections import router as sections_router
from api.routes.search import router as search_router
from api.routes.highlight import router as highlight_router
from api.routes.export import router as export_router




app = FastAPI(title="AI Document Intelligence")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(deals_router)
app.include_router(sections_router)
app.include_router(search_router)
app.include_router(highlight_router)
app.include_router(export_router)