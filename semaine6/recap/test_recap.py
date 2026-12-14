from recap import construire_recap


def test_une_faite_une_a_faire():
    taches = [
        {"id": 1, "titre": "Lire", "fait": True},
        {"id": 2, "titre": "Coder", "fait": False},
    ]
    assert construire_recap(taches) == "Tâches à faire : 1\n- 2 - Coder\n"


def test_toutes_faites():
    taches = [
        {"id": 1, "titre": "Relire", "fait": True},
        {"id": 2, "titre": "Ecrire code a la main", "fait": True},
    ]
    assert construire_recap(taches) == "Aucune tâche à faire aujourd'hui.\n"


def test_liste_vide():
    assert construire_recap([]) == "Aucune tâche à faire aujourd'hui.\n"