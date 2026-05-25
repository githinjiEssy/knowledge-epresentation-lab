import json

def load_json(filename='knowledge_base.json'):
    # Load the knowledge base from a JSON file safely.
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"❌ Error: Could not find '{filename}' in the root directory.")
        return None

def display_symptoms(symptoms):
    # Display the symptoms in a readable format.
    print("\n========================================")
    print("      AVAILABLE SYMPTOMS IN SYSTEM      ")
    print("========================================")

    if not symptoms:
        print("No symptoms found in the knowledge base.")
        return
    
    for key, symptom in symptoms.items():
        print(f" [{key.zfill(2)}] {symptom}")
    print("========================================")

def get_user_symptoms(symptoms):
    # Get user input for symptoms, tracking selections strictly as strings.
    user_symptoms = []
    print("\nPlease enter the numbers corresponding to your symptoms.")
    print("Type 'done' when you are finished making your selections.")

    while True:
        user_input = input("\nEnter symptom number: ").strip()

        if user_input.lower() == 'done':
            break

        # Validate that the string key exists in our symptoms map
        if user_input not in symptoms:
            print("❌ Invalid input. Please enter a valid symptom number from the list.")
            continue

        # Prevent duplicate entries in the tracking list
        if user_input in user_symptoms:
            print("💡 You have already added that symptom.")
            continue

        user_symptoms.append(user_input)  # Saved explicitly as a string key
        
    return user_symptoms

def diagnose(rules, user_symptoms):
    # Diagnose based on user symptoms, checking if rule requirements are met.
    possible_diagnoses = []

    # Iterate over the rules dict values
    rule_iterable = rules.values() if isinstance(rules, dict) else rules

    for rule in rule_iterable:
        # Map both elements to the same type to be absolutely safe
        required_symptoms = [str(s) for s in rule["symptoms"]]
        
        # Check if every single required symptom is present in user selections
        if all(symptom in user_symptoms for symptom in required_symptoms):
            possible_diagnoses.append(rule["disease"])

    return possible_diagnoses

def main():
    # Load the knowledge base
    knowledge_base = load_json()
    if not knowledge_base:
        return

    # Display symptoms to the user
    display_symptoms(knowledge_base['symptoms'])

    # Get user symptoms (returned as a list of string keys)
    user_symptoms = get_user_symptoms(knowledge_base['symptoms'])

    # Check if any symptoms were selected before proceeding with diagnosis
    if not user_symptoms:
        print("\nNo symptoms were selected. Exiting diagnosis process.")
        return

    # Display the selected symptoms back to the user safely
    print("\nYou selected:")
    for s in user_symptoms:
        print(f" - {knowledge_base['symptoms'][s]}")

    # Diagnose based on user symptoms
    possible_diagnoses = diagnose(knowledge_base['rules'], user_symptoms)

    # Display possible diagnoses
    print("\n" + "="*40)
    print("                DIAGNOSIS               ")
    print("="*40)
    if possible_diagnoses:
        print("Based on your symptoms:")
        for diagnosis in possible_diagnoses:
            print(f" You may have: {diagnosis}")
    else:
        print(" ❌ NO EXACT MATCH FOUND.")
        print("The symptoms provided do not match any complete diagnostic rule criteria.")
    print("="*40)

if __name__ == "__main__":
    main()