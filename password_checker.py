import random
import hashlib
import requests
import math
import string
import tkinter as tk
from tkinter import messagebox

# Exercice 1 : Verifier la longueur du mot de passe

def check_length ( password ) :
    
    if len(password) >= 12 :
        return True
    else :
        return False

# Test de la fonction
"""
test_password = " MonMotDePasse123 !"
if check_length ( test_password ) :
    print (" Longueur OK")
else :
    print (" Mot de passe trop court ")
"""    
    
    
# Exercice 2 : Vérifier les Majuscules et Minuscules

def check_upper_lower ( password ) :
    
    has_upper = False
    has_lower = False

    for char in password :
        if char.isupper() :
            has_upper = True
        elif char.islower () :
            has_lower = True

    if has_upper and has_lower == True :
        return True
    else :
        return False

# Test
"""
test_password = " MonMotDePasse123 !"
if check_upper_lower ( test_password ) :
    print (" Majuscules et minuscules OK")
else :
    print (" Manque majuscules ou minuscules ")
"""    
    

# Exercice 3 : Vérifier les Chiffres

def check_digit ( password ) :
    
    has_digit = False
    
    for char in password :
        if char.isdigit() :
            has_digit = True
    
    if has_digit == True :
        return True
    else :
        return False

# Test
"""
test_password = " MonMotDePasse123 !"
if check_digit ( test_password ) :
    print (" Chiffres OK")
else :
    print (" Pas de chiffre ")
"""    
    

# Exercice 4 : Vérifier les Caractères Spéciaux

def check_special ( password ) :
    
    special_chars = "!@#$%&*()_+-=[]{}|;:’,.<>?/"
    has_special = False
    
    for char in password :
        if char in special_chars :
            has_special = True

    if has_special == True :
        return True
    else :
        return False
    
# Test
"""
test_password = " MonMotDePasse123 !"
if check_special ( test_password ) :
    print (" Caracteres speciaux OK")
else :
    print (" Pas de caractere special ")
"""    
    

# Exercice 5 : Fonction Complète

def analyze_password ( password ) :
    
    score = 0
    feedback = []
    
    if check_length ( password ) :
        score += 1
        feedback.append("Longueur suffisante")
    else :
        feedback.append("Trop court (min 12 caracteres)")
    
    if check_digit ( password ) :
        score += 1
        feedback.append("Have digits")
    else :
        feedback.append("Does not have digits")
        
    if check_upper_lower ( password ) :
        score += 1
        feedback.append("Have uppercase and lowercase letters")
    else :
        feedback.append("Does not have uppercase and lowercase letters")
        
    if check_special ( password ) :
        score += 1
        feedback.append("Have special caracteres")
    else :
        feedback.append("Does not have special caracteres")
    
    common_passwords = ["password ", "123456", "azerty", "qwerty"]
    
    if password.lower() not in common_passwords :
        score += 1
        feedback.append("Pas un mot de passe commun")
    else :
        feedback.append(" Mot de passe trop commun !")
        
    return score , feedback
 
# Test
"""
password = input("Entrez un mot de passe a tester : ")
score , feedback = analyze_password ( password )

print ("\n" + "=" *50)
print (f" SCORE : { score }/5 ")
print ("=" *50)
for message in feedback :
    print ( message )
if score == 5:
    print ("\n Excellent! Mot de passe tres fort!")
elif score >= 3:
    print ("\n Mot de passe moyen, peut etre ameliore")
else :
    print ("\n Mot de passe faible, a changer!")
"""       


# Exercice 6 : Générateur de Mot de Passe

def generate_password(length=12) :
    
    # Tous les caracteres possibles
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = "!@#$%&*~{([-_)]=+}"
    
    password = [
        random . choice ( lowercase ),
        random . choice ( uppercase ),
        random . choice ( digits ),
        random . choice ( special )
    ]
    
    # Completer avec des caracteres aleatoires
    all_chars = lowercase + uppercase + digits + special
    for i in range ( length - 4):
        password . append (random.choice (all_chars))
    random . shuffle ( password )
    return ''. join ( password )

# Test
"""
print ("\n Generateur de mot de passe : ")
for i in range (5):
    new_password = generate_password(16)
    print (f"{i +1}.{ new_password }")
"""
 
 
# MAIN Program
"""
def main():
    
    print("=" * 52)
    print ("     VERIFICATEUR DE SECURITE DES MOTS DE PASSE ")
    print("=" * 52)
    
    while True :
        print ("\n Que voulez-vous faire ?")
        print ("\n 1. Verifier un mot de passe")
        print ("\n 2. Generer un mot de passe fort")
        print ("\n 3. Quitter ")
        choix = input("\n Votre choix(1-3) : ")
        
        if choix == "1" :
            password = input("\n Entrez le mot de passe a verifier : ")
            score , feedback = analyze_password(password)
            print ("\n" + "=" * 50)
            print (f" RESULTAT : { score }/5")
            print ("=" * 50)
            
            for msg in feedback :
                print (msg)
            
        elif choix == "2" :
            longueur = input ("Longueur souhaitee (defaut 16): ")
            longueur = int(longueur) if longueur else 16
            new_pass = generate_password(longueur)
            print (f"\n Votre nouveau mot de passe : {new_pass}")
            print ("Copiez-le dans un gestionnaire de mots de passe !")
        elif choix == "3":
            print ("\n Au revoir! Restez en securite! ")
            break
        else :
            print ("\n Choix invalide!")


if __name__ == "__main__":
    main()
"""   
    
  
  
root = tk.Tk()
root.title("Password Security Checker")
root.geometry("450x500")
tk.Label(root, text="Enter Password :", font=("Arial", 18, "bold")).pack(pady=(15,5))
password_entry = tk.Entry(root, font=(12), width=30)
password_entry.pack(pady=10)


def check_password_gui():
    password = password_entry.get()
    score, feedback = analyze_password(password)
    
    if score == 5:
        result_text = "Excellent! Mot de passe tres fort! \n\n"
    elif score >= 3:
        result_text = "Mot de passe moyen, peut etre ameliore \n\n"
    else :
        result_text = "Mot de passe faible, a changer! \n\n"

    result_text += f"Score: {score}/5\n\n"
    result_text += "\n".join(feedback)
    
    crack_time = estimate_crack_time(password)
    readable_time = format_time(crack_time)

    result_text += f"\n\nEstimated crack time:\n{readable_time}"

    result_label.config(
        text=result_text,
        font=("Arial", 11, "bold")
        )
 
 
def generate_password_gui():
    new_pass = generate_password(16)

    password_entry.delete(0, tk.END)
    password_entry.insert(0, new_pass)

    result_label.config(
        text=f"✓ New strong password generated\n\n{new_pass}",
        #fg="green",
        font=("Segoe UI", 11, "bold")
    )
    
    
def check_breach_gui():
    password = password_entry.get()

    if not password:
        result_label.config(
            text="Enter a password first!",
            #fg="red",
            font=("Segoe UI", 11, "bold")
        )
        return

    result_label.config(
        text="Checking breach database...",
        #fg="blue",
        font=("Segoe UI", 11, "bold")
    )
    root.update()  # refresh GUI immediately

    count = check_pwned(password)

    if isinstance(count, str):
        result_label.config(text=count, fg="red")
    elif count > 0:
        result_label.config(
            text=f"⚠ This password was found {count} times in data breaches!",
            #fg="red",
            font=("Segoe UI", 11, "bold")
        )
    else:
        result_label.config(
            text="✅ Password not found in breach database",
            #fg="green",
            font=("Segoe UI", 11, "bold")
        )
    
    
def estimate_crack_time(password):

    if is_very_weak(password):
        return 0

    charset = 0
    
    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(c in "!@#$%&*~{([-_)]=+}" for c in password):
        charset += 32

    length = len(password)

    combinations = charset ** length

    guesses_per_sec = 1e10   # attacker speed
    
    seconds = combinations / guesses_per_sec

    return seconds
    

def format_time(seconds):

    if seconds == 0:
        return "Instantly cracked"
    elif seconds < 1:
        return "Less than 1 second"
    elif seconds < 60:
        return f"{seconds:.2f} seconds"
    elif seconds < 3600:
        return f"{seconds/60:.2f} minutes"
    elif seconds < 86400:
        return f"{seconds/3600:.2f} hours"
    elif seconds < 31536000:
        return f"{seconds/86400:.2f} days"
    else:
        return f"{seconds/31536000:.2f} years"
    

COMMON_PASSWORDS = ["password", "123456", "hello", "admin", "qwerty"]

def is_very_weak(password):
    if password.lower() in COMMON_PASSWORDS:
        return True
        
    if password.isdigit():
        return True
        
    if password.isalpha() and len(password) < 8:
        return True
        
    if len(set(password)) <= 2:
        return True
        
    return False


def check_pwned(password):

    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url)

    if response.status_code != 200:
        return "Error contacting API"

    hashes = response.text.splitlines()

    for line in hashes:
        h, count = line.split(":")
        if h == suffix:
            return int(count)

    return 0


tk.Button(root, text="Check Password", font=("Arial", 11), command=check_password_gui).pack(pady=10)
tk.Button(root, text="Generate Password", font=("Arial", 11), command=generate_password_gui).pack()
tk.Button(root, text="Check Breach", font=("Arial", 11), command=check_breach_gui).pack(pady=10)
result_label = tk.Label(root, text="", justify="left")
result_label.pack(pady=20)

root.mainloop()
