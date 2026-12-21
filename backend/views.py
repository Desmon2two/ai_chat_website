from uuid import uuid4

from django import forms
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.template.loader import get_template

from .localModel import askModel


# Create your views here.
def index(request: Request) -> HttpResponse:
    class promptForm(forms.Form):
        prompt = forms.CharField(
            label="Your prompt",
            min_length=1,
            max_length=2000,
        )

    if request.method == "POST":
        # HERE GOES REQUEST PROCESSING
        form = promptForm(request.POST)
        clean_form = promptForm()
        if form.is_valid():
            prompt = form.cleaned_data["prompt"]
            answer = askModel(prompt)
            return render(
                request,
                "backend/chat.html",
                {"prompt": prompt, "answer": answer, "form": clean_form},
            )
    else:
        form = promptForm()
        return render(request, "backend/base.html", {"form": form})
