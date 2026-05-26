% disease(DiseaseName, SeverityColor, Solution)

disease(flu, green, 'Rest, drink fluids, and take antipyretics if needed.') :-
    has_symptom(fever),
    has_symptom(cough),
    has_symptom(fatigue).

disease(measles, orange, 'Consult a doctor, ensure vaccination, and get plenty of rest.') :-
    has_symptom(fever),
    has_symptom(headache),
    has_symptom(rash).

disease(food_poisoning, orange, 'Stay hydrated, rest, and consult a doctor if severe.') :-
    has_symptom(stomach_pain),
    has_symptom(diarrhea),
    has_symptom(nausea).

disease(covid19, orange, 'Isolate yourself, monitor symptoms, and consult a healthcare provider.') :-
    has_symptom(fever),
    has_symptom(cough),
    has_symptom(shortness_of_breath).

disease(meningitis, red, 'Seek immediate medical attention; may require hospitalization.') :-
    has_symptom(fever),
    has_symptom(headache),
    has_symptom(stiff_neck).

disease(dengue_fever, orange, 'Rest, stay hydrated, and consult a doctor for monitoring.') :-
    has_symptom(joint_pain),
    has_symptom(fever),
    has_symptom(fatigue).

disease(heart_attack, red, 'Call emergency services immediately!') :-
    has_symptom(chest_pain),
    has_symptom(shortness_of_breath),
    has_symptom(sweating).

disease(diabetes, orange, 'Consult a doctor, monitor blood sugar, and manage diet and medication.') :-
    has_symptom(thirst),
    has_symptom(frequent_urination),
    has_symptom(fatigue).

disease(allergy, green, 'Avoid allergens, take antihistamines, and consult a doctor if severe.') :-
    has_symptom(runny_nose),
    has_symptom(sneezing),m
    has_symptom(itchy_eyes).

disease(ibs, green, 'Follow a proper diet, manage stress, and consult a doctor.') :-
    has_symptom(abdominal_pain),
    has_symptom(bloating),
    has_symptom(diarrhea).
