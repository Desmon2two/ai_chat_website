from uuid import uuid4

from django import forms
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.template.loader import get_template

from .localModel import askModel


# Create your views here.
def index(request: Request) -> HttpResponse:
    return render(request, "backend/index.html")


def chat(request: Request) -> HttpResponse:
    if request.method = "POST":
        class promptForm(forms.Form):
            prompt = forms.CharField(
                label="Your prompt",
                min_length=1,
                max_length=2000,
                class_name="form__text-input",
            )
        form = promptForm(request.POST)
            # HERE GOES REQUEST PROCESSING
        answer = askModel(form.prompt)
        return render("chat", prompt, answer)
    else:
        return redirect("/")
