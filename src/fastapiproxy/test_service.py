from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get("/test")
async def test():
    return {"message": "Hello World"}


@app.get("/othertest")
async def test2():
    return {"message": "Hello World"}

def main() -> None:
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()