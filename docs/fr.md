# Migrer une intention AVAROS vers SkillKit

[Accueil](../README.md) · [Guide technique en anglais](migration.md)

Quel est le taux de rebut de la ligne 2 aujourd’hui ? Cette question permet de vérifier trois choses lors de la migration d’une compétence OVOS vers SkillKit. Il faut conserver le bon indicateur, la bonne ligne et la bonne période.

L’exemple reprend [l’intention anglaise d’AVAROS](https://github.com/RaptorBlingx/AVAROS/blob/32ec489fdf0801250e69429e5a22f88fa91b4dc6/skill/locale/en-us/kpi.scrap_rate.intent) et y ajoute deux formulations avec une période explicite. Les questions et les réponses de cette démonstration sont en anglais. Les deux valeurs sont fictives. Aucun compte, microphone ou accès à une usine n’est nécessaire.

## Essai local

Sous Linux ou macOS, avec Python 3.11, exécutez les commandes suivantes.

```sh
git clone https://github.com/thalovant/thalovant-skillkit-avaros-example.git
cd thalovant-skillkit-avaros-example
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install .
python examples/try_it.py "What is the scrap rate for Line 2 today?"
python -m unittest discover -s tests -v
```

Vous devriez obtenir **3,1 %**. Remplacez « Line 2 » par « Line 1 » pour obtenir **2,8 %**. Essayez ensuite « Line 12 ». Le gestionnaire doit vous inviter à préciser la ligne. Le script intercepte la réponse avant la synthèse vocale et affiche les données associées. Il appelle directement le gestionnaire.

## Ce qui change dans le code

Comparez le [gestionnaire OVOS](../examples/without_skillkit.py) et [sa version SkillKit](../thalovant_skill_scrap_rate/__init__.py). Les deux exemples utilisent la [même fonction de calcul](../thalovant_skill_scrap_rate/measurement.py). OVOS continue de reconnaître l’intention. SkillKit lit la question avec `self.utterance(message)` et adresse la réponse à la session d’origine avec `self.speak_to(message, reply.text, meta=reply.metadata)`.

## Passer à vos données

1. Gardez les règles d’accès, la résolution des équipements et des périodes, le service de requêtes, la journalisation et les métadonnées d’AVAROS. Les valeurs fixes servent uniquement à tester le traitement des messages.
2. Créez le paquet avec `python -m pip wheel --no-deps . -w dist`. Installez une seule version de l’intention à la fois sur un hub de test. Gardez le paquet précédent pour pouvoir revenir en arrière.
3. Posez une question par appareil, puis vérifiez la ligne, l’unité et le destinataire de chaque réponse. Testez aussi les périodes inconnues, les accès refusés et les données manquantes.
4. Comparez les deux versions avec les mêmes données. Mesurez le premier appel séparément des requêtes suivantes.

[Tutoriel](https://docs.thalovant.com/fr/developers/skillkit-tutorial/) · [Environnement d’exécution](https://docs.thalovant.com/fr/developers/skillkit-runtime/) · [Fonctionnalités](https://docs.thalovant.com/fr/developers/skillkit-capabilities/) · [Crédits](../NOTICE)

## Vérifications

Nous avons installé le paquet dans un environnement de test avec SkillKit 0.43.1, OVOS Core et HiveMind. Les quatre questions qui précisaient la ligne ont donné le taux attendu, que le numéro soit écrit en chiffres ou en lettres. Sans numéro de ligne, la compétence a demandé de préciser la ligne. Les [cinq essais](migration.md#what-we-checked) ont inclus la reconnaissance de l’intention. Les tests locaux avec Python 3.11 et SkillKit 0.44.0 ont aussi réussi.
