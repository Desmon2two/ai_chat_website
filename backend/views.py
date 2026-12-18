from uuid import uuid4

from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.template.loader import get_template

from .localModel import askModel


# Create your views here.
def index(request: Request) -> HttpResponse:
    return render(request, "backend/index.html")


def ask(request: Request):
    prompt: str = str(request.body, "utf-8")
    content: str = askModel(input)
    # ToDo:
    # Figure out how to generate uuid --- DONE ---
    # Figure out what does form returns - bytes, and what it's body consists of.
    # Figure out redirection
    uuid: UUID = uuid4()
    return redirect(f"/{uuid}/", prompt, content)


def chat(request: Request, prompt: str, content: str) -> HttpResponse:
    return render(
        request,
        get_template("backend/chat.html"),
        {"content": content, "prompt": prompt},
    )
