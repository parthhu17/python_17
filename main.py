from fastapi import FastAPI

app = FastAPI()
users = ["user1", "user2", "user3"]

@app.get("/health")
def health_check():
    return {"status": users}

@app.get("/user")
def get_user():
    return {"User": users}

@app.get("/user/{id}")
def get_user(id: int):
    return  {"User": users[id]}


@app.post("/user/{name}")
def add_user(name: str):
    users.append(name)
    return {
        "message": f"User {name} added successfully",
    }
