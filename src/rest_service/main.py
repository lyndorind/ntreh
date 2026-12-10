from fastapi import FastAPI

app = FastAPI(title="CI/CD Lab 2 REST Service", version="0.1.0")


@app.get("/")
def read_root():
    return {"message": "REST Service is running", "author": "Nikita Trehub"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/info")
def service_info():
    return {"service": "rest-service", "version": "0.1.1"}


ITEMS = [{"id": 1, "name": "Carabiner"}, {"id": 2, "name": "Rope"}]


@app.get("/items")
def get_items():
    return {"items": ITEMS}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in ITEMS:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}
