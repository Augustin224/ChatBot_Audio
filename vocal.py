#Un Assistant vocal d'Augustin Koulemou.....

# importation des packages
# J'ai bien pris le temps de spécifier chaque ligne ou groupe de ligne avec les explications
import customtkinter as ctk
import speech_recognition as sr
import pyttsx3
from youtube_search import YoutubeSearch
import webbrowser

# Initialiser la reconnaissance vocale et la synthèse vocale
reconnaissance = sr.Recognizer() #Crée un objet Recognizer qui va gérer la reconnaissance vocale (écouter et convertir l'audio en texte).
engine = pyttsx3.init() #Initialise le moteur de synthèse vocale pour que l'assistant puisse "parler".

# Fonction pour parler (synthèse vocale)
def parler(text):
    engine.say(text) # Ajoute le texte à la file d'attente pour être prononcé
    engine.runAndWait() #Bloque le programme jusqu'à ce que la parole soit terminée

# Fonction pour écouter et reconnaitre la voix
def reconnaissance_vocal():
    with sr.Microphone() as source: #Ouvre le microphone comme source audio. Le with garantit que le microphone sera correctement fermé après usage.
        reconnaissance.adjust_for_ambient_noise(source) #Pourquoi ? Analyse le bruit ambiant pendant ~1 seconde pour mieux filtrer les sons parasites et améliorer la reconnaissance.
        print("Parler maintenant") #Affiche un message dans la console pour informer l'utilisateur.
        try:
            audio = reconnaissance.listen(source) #Écoute le microphone et capture l'audio jusqu'à détecter un silence.
            command = reconnaissance.recognize_google(audio, language="fr-FR") #Envoie l'audio à l'API Google Speech Recognition pour le convertir en texte français.
            print(f"Vous avez dit : {command}")
            return command #Affiche et retourne la commande reconnue.
        except sr.UnknownValueError: #Pourquoi ? Gère le cas où l'audio n'est pas compréhensible (bruit, parole incompréhensible).
            parler("Je n'ai pas compris")
            return ""
        except sr.RequestError:
            parler("Erreur de connexion")
            return ""

# Fonction d'exécution des commandes
def execute_command(): #Appelle la reconnaissance vocale et récupère la commande.
    command = reconnaissance_vocal()
    if "joue" in command.lower(): #Vérifie si le mot "joue" est dans la commande (.lower() pour ignorer la casse).
        song_name = command.replace("joue", "").strip() #Extrait le nom de la chanson en supprimant "joue" et les espaces superflus.
        parler(f"Recherche de {song_name} sur Youtube.") #Confirme vocalement la recherche.

        # Recherche Youtube
        results = YoutubeSearch(song_name, max_results=1).to_dict() #Recherche la chanson sur YouTube et récupère le premier résultat sous forme de dictionnaire.
        if results: #Si un résultat existe, construit l'URL YouTube avec l'ID de la vidéo.
            video_id = results[0]["id"]
            video_url = f"https://www.youtube.com/watch?v={video_id}"
            parler(f"Lecture de {results[0]['title']}.")
            webbrowser.open(video_url) # Annonce le titre et ouvre la vidéo dans le navigateur.
        else:
            parler("Aucune vidéo trouvée")

    elif "ouvre youtube" in command.lower(): # Pourquoi ? Permet d'ouvrir YouTube directement sans recherche spécifique.
        webbrowser.open("https://www.youtube.com/")

    elif "ferme" in command.lower(): # Pourquoi ? Permet de fermer l'application vocalement.
        parler("Fermeture de l'application")
        app.quit()

    else:
        parler("Commande non reconnue") # Gère les commandes non comprises.

              #  Configuration de l'interface graphique
ctk.set_appearance_mode("dark") # Active le thème sombre pour toute l'application.
ctk.set_default_color_theme("blue") # Définit le thème de couleur (bleu) pour les widgets.

#Crée la fenêtre principale avec un titre et une taille fixe.
app = ctk.CTk()
app.title("Assistant Vocal_Augustin")
app.geometry("500x400")

# Label d'instructions
# Bouton pour activer la reconnaissance vocale # Crée et affiche un label d'instructions avec un espacement vertical de 30 pixels.
label = ctk.CTkLabel(app, text="Cliquez sur le bouton pour jouer une Music sur YOUTUBE\n", font=("Helvetica", 16))
label.pack(pady=30)

#Crée un bouton qui appelle execute_command() quand on clique dessus.
Bouton_ecoute = ctk.CTkButton(app, text="ECOUTER...", command=execute_command, font=("Helvetica", 14), height=50, width=200)
Bouton_ecoute.pack(pady=20)

#Crée un bouton rouge pour quitter l'application.
# Bouton pour quitter l'application
Bouton_QUITTER = ctk.CTkButton(app, text="QUITTER...", command=app.quit, font=("Helvetica", 14), height=50, width=200, fg_color="red")
Bouton_QUITTER.pack(pady=20)
#Crée un bouton rouge pour quitter l'application.
app.mainloop()