from fastapi import FastAPI
from routes import postt, gett, putt, patchh, delt


app = FastAPI()


app.include_router(gett.router)
app.include_router(postt.router)
app.include_router(putt.router)
app.include_router(patchh.router)
app.include_router(delt.router)


@app.on_event("startup")
def setup():
    print('='*50)
    print('='*50)
    print('Started'.center(50,'='))
    print('='*50)
    print('='*50)


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(
        'app:app',
        reload=True
    )