from fastapi import FastAPI
import uvicorn


app = FastAPI()


arr = {
    1 : "c++",
    2 : "java"
}

@app.get("/")
async def root():
    return {"mes": "hello world"}


@app.get("/delen")
async def delen( a: int , b  : int):
    return  a/b

@app.get("/summ")
async def summ( a: int , b  : int):
    return  a+b


@app.get("/umnog")
async def umnog( a: int , b  : int):
    return  a*b



@app.get("/{item_id}")
async def arrs(item_id):
    return {"mes": arr.get(item_id)}
 



if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )