

# Importation du module Flask (slide 98)
from flask import Flask, render_template, request, redirect, url_for
import json

# Instanciation de l'application Flask (slide 99)
app = Flask(__name__)


persons = [
    {"nom": "nom-1", "prenom": "prenom-1", "points": 5},
    {"nom": "nom-2", "prenom": "prenom-2", "points": 10},
    {"nom": "nom-3", "prenom": "prenom-3", "points": 15},
]



# Route / : page d'accueil(slide 105)
@app.route('/')
def index():
    # (slide 123 : Paramètres GET)
    order = request.args.get('order', 'asc')

    # Copie de la liste (slide 26)
    sorted_persons = list(persons)

    # Tri via reverse() (slide 26)
    if order == 'desc':
        sorted_persons.reverse()

    # Calcul du total des points : boucle for (slide 38)
    total_points = 0
    for p in sorted_persons:
        total_points += p["points"]

    # render_template : injection de variables (slide 126)
    return render_template(
        'index.html',
        persons=sorted_persons,
        lignes=len(sorted_persons),
        total_points=total_points,
        order=order
    )



@app.route('/formAdd')
def form_add():
    # Retourner un document HTML (slide 113)
    return render_template('formAdd.html')



@app.route('/addPerson', methods=['POST'])
def add_person():
    # request.form : récupération des champs (slide 132)
    nom = request.form.get('nom', '').strip()
    prenom = request.form.get('prenom', '').strip()
    points_str = request.form.get('points', '').strip()

    # Condition (slide 35)
    if nom and prenom and points_str.isdigit():
        # Ajouter un dictionnaire à une liste (slide 26)
        persons.append({
            "nom": nom,
            "prenom": prenom,
            "points": int(points_str)
        })

    # Redirection vers l'index (slide 105)
    return redirect(url_for('index'))



@app.route('/formDelete')
def form_delete():
    return render_template('formDelete.html', persons=persons)


# Route /deletePerson : traite la suppression (slide 131)

@app.route('/deletePerson', methods=['POST'])
def delete_person():
    # Récupération de l'ID (slide 132)
    id_str = request.form.get('id', '').strip()

    if id_str.isdigit():
        idx = int(id_str) - 1
        if 0 <= idx < len(persons):
            
            del persons[idx]

    return redirect(url_for('index'))



@app.route('/dataJson')
def data_json():
    total_points = 0
    for p in persons:
        total_points += p["points"]

    # Création d'un dictionnaire (slide 31)
    data = {
        "data": persons,
        "lignes": len(persons),
        "points": total_points
    }

    json_str = json.dumps(data, indent=4, ensure_ascii=False)

    return render_template('dataJson.html', json_str=json_str)


# Lancement du serveur Web (slide 90)

if __name__ == '__main__':
    app.run(debug=True)