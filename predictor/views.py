from django.shortcuts import render
from .models import NameEntry

# Ee perlu ending rule ki opposite ga untayi, vatini mundhe check cheyyali
MALE_EXCEPTIONS = ["balaji", "krishna", "rama", "Uday", "hari", "sai", "ravi", "gopi", "mani", "kiran", "pavan", "chandu", "naveen", "uday", "ajay", "vijay", "sanjay"]
FEMALE_EXCEPTIONS = ["renuka", "priya", "divya", "sita", "lakshmi", "pooja", "sneha"]

def guess_by_ending(name):
    name = name.lower().strip()
    # 1. Mundhu exception list lo unda chudu
    if name in MALE_EXCEPTIONS:
        return "Male"
    if name in FEMALE_EXCEPTIONS:
        return "Female"
    # 2. Tarvatha ending chusi guess cheyyi
    if name.endswith(("a", "ya", "tha", "na")):
        return "Female"
    if name.endswith(("ay", "u", "n", "sh", "v", "k", "r", "m", "d", "ji")):
        return "Male"
    return "Unknown"

def home(request):
    result = None
    name_input = ""
    if request.method == "POST":
        name_input = request.POST.get("name").lower().strip()
        entry = NameEntry.objects.filter(name=name_input).first()
        if entry:
            result = entry.gender + " (Gurthu pettukunna!)"
        else:
            result = guess_by_ending(name_input)

        if "correct_gender" in request.POST:
            correct = request.POST.get("correct_gender")
            if entry:
                entry.gender = correct
                entry.save()
            else:
                NameEntry.objects.create(name=name_input, gender=correct)
            result = correct + " (Learn chesukunna!)"
    return render(request, "home.html", {"result": result, "name_input": name_input})