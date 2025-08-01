import uvicorn
from fastapi import FastAPI
from project.controller.v1.admin import general

app = FastAPI()


app.include_router(general.router, tags=['Manage student'] )


if __name__ == '__main__':
    uvicorn.run(app)


