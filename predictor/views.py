from django.shortcuts import render
from .models import NameEntry
import csv
import io

FEMALE_NAMES = ["renuka","priya","supriya","blessy","anitha","sita","lakshmi","divya","sravani","keerthi","pooja","sneha","anusha","swathi","ramya"]
MALE_NAMES = ["sanjay","rahul","arjun","kiran","venkat","ram","krishna","surya","vijay","manoj","naveen","pavan","chandu","ravi","buddy"]

LUCKY_COLOURS = {
    1: "Gold",
    2: "White",
    3: "Yellow",
    4: "Blue",
    5: "Green",
    6: "Pink",
    7: "Purple",
    8: "Red",
    9: "Orange",
}

def get_lucky(name):
    total = sum(ord(ch) for ch in name.lower() if ch.isalpha())
    lucky_number = (total % 9) + 1
    lucky_colour = LUCKY_COLOURS[lucky_number]
    return lucky_number, lucky_colour

def predict_name(name):
    name = name.lower().strip()
    entry = NameEntry.objects.filter(name=name).first()
    if entry:
        return entry.gender, 98
    if name in FEMALE_NAMES:
        return "Female", 92
    if name in MALE_NAMES:
        return "Male", 92
    if name.endswith("a") or name.endswith("i"):
        return "Female", 72
    if name.endswith("n") or name.endswith("r") or name.endswith("h"):
        return "Male", 68
    return "Unknown", 50

def home(request):
    result = None
    confidence = None
    name_input = ""
    bulk_results = None
    lucky_number = None
    lucky_colour = None

    if request.method == "POST":
        # 1. Bulk Upload
        if "csv_file" in request.FILES:
            csv_file = request.FILES["csv_file"]
            data = csv_file.read().decode("utf-8")
            reader = csv.reader(io.StringIO(data))
            bulk_results = []
            for row in reader:
                if row:
                    n = row[0].strip()
                    if n.lower() != "name" and n != "":
                        g, c = predict_name(n)
                        ln, lc = get_lucky(n)
                        bulk_results.append({"name": n, "gender": g, "confidence": c, "lucky_number": ln, "lucky_colour": lc})
        # 2. Single Name
        elif request.POST.get("name"):
            name_input = request.POST.get("name").lower().strip()
            result, confidence = predict_name(name_input)
            lucky_number, lucky_colour = get_lucky(name_input)
            if "correct_gender" in request.POST:
                correct = request.POST.get("correct_gender")
                entry = NameEntry.objects.filter(name=name_input).first()
                if entry:
                    entry.gender = correct
                    entry.save()
                else:
                    NameEntry.objects.create(name=name_input, gender=correct)
                result = correct
                confidence = 100

    return render(request, "home.html", {"result": result, "confidence": confidence, "name_input": name_input, "bulk_results": bulk_results, "lucky_number": lucky_number, "lucky_colour": lucky_colour})