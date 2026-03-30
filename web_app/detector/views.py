import pickle
import os
from django.shortcuts import render

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_ROOT = os.path.dirname(BASE_DIR)

model = pickle.load(open(os.path.join(PROJECT_ROOT, 'ml_model', 'model.pkl'), 'rb'))
vectorizer = pickle.load(open(os.path.join(PROJECT_ROOT, 'ml_model', 'vectorizer.pkl'), 'rb'))

def home(request):
    result = ""
    confidence = ""
    message_text = ""

    if request.method == "POST":
        message = request.POST.get('message')
        message_text = message

        data = vectorizer.transform([message])

        prediction = model.predict(data)[0]
        prob = model.predict_proba(data)[0]
        confidence_score = max(prob) * 100

        if prediction == 1:
            result = "Spam ❌"
        else:
            result = "Not Spam ✅"

        confidence = f"{confidence_score:.2f}%"

    return render(request, 'index.html', {
        'result': result,
        'confidence': confidence,
        'message': message_text
    })