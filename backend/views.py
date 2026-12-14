from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import get_template

from .localModel import askModel


# Create your views here.
def index(request: Request) -> HttpResponse:
    return render(request, "backend/index.html")


def chat(request: Request, chat_id: uuid) -> HttpResponse:
    input: str = request.body.prompt
    content = askModel(input)
    return render(
        request, get_template("backend/chat.html"), {"content": content, "input": input}
    )
