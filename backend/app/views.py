from django.shortcuts import render
from translate import Translator
def home(request):
    result = ""
    if request.method == "POST":
        text = request.POST.get("translate", "")
        language = request.POST.get("language", "ta")
        try:
            translator = Translator(to_lang=language)
            result = translator.translate(text)
        except Exception as e:
            result = "Translation failed. Please try again later."
    return render(request, "index.html", {"result": result})