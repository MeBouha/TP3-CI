"""API FastAPI du TP2 avec opérations arithmétiques et CRUD."""

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    """Renvoie un message de vérification."""
    return {"message": "it works !"}

@app.get("/addition")
def add_numbers(a: int, b: int):
    """Renvoie la somme de a et b."""
    return {"result a+b=": a + b, "developer": "Dev1"}


@app.get("/soustraction")
def subtract_numbers(a: int, b: int):
    """Renvoie la différence entre a et b."""
    return {"result a-b=": a - b, "developer": "Dev1"}


@app.post("/multiply")
def multiply_numbers(a: int, b: int):
    """Renvoie le produit de a et b."""
    return {"result a*b=": a * b, "developer": "Dev2"}


@app.post("/divide")
def divide_numbers(a: int, b: int):
    """Renvoie le quotient de a par b si b n'est pas nul."""
    if b == 0:
        return {"error": "Division by zero is not allowed"}
    return {"result a/b=": a / b, "developer": "Leader"}


@app.delete("/remove/{item_id}")
def delete_item(item_id: int):
    """Supprime l'élément identifié par item_id."""
    return {"message": f"Item {item_id} deleted successfully"}

@app.put("/update/{item_id}")
def update_item(item_id: int, name: str):
    """Met à jour le nom de l'élément identifié par item_id."""
    return {"message": f"Item {item_id} updated successfully", "new_name": name}
