from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")  # tell FastAPI where HTML files are located


@app.get("/", response_class=HTMLResponse)  # URL for home page
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/submit", response_class=HTMLResponse)  # URL for submit page
def submit_form(request: Request, name: str = Form(...), age: int = Form(...), email: str = Form(...),password:int=Form(...)):
    if password == 123:
        return templates.TemplateResponse(
            "result.html",
            {
                "request": request,
                "name": name,
                "age": age,
                "email": email,
                "password":password
            }
        )
    else:
        return templates.TemplateResponse("wrong_pass.html",{"request": request})
