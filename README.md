# Brune Cœur Rouge — vitrine pédagogique

Projet étudiant HTML/CSS d'Imam : catalogue de fruits, légumes et jus, catégories et fiches produit. Cette version est une **démonstration**, sans commande, paiement ni formulaire de contact.

## Démonstration

Ouvrir [la démo GitHub Pages](https://imame8.github.io/site1/).

Pour consulter les fichiers en local, ouvrir `index.html` dans un navigateur. Aucun service externe ni installation de dépendances n'est nécessaire.

## Réorganisation du 9 décembre 2026

`site1` et `site-de-vente1` sont deux versions du même projet et partagent leurs ressources. `site1` est conservé comme dépôt principal car il possède déjà une entrée `index.html` et une configuration GitHub Pages. Ses pages avaient un encodage de texte endommagé ; le HTML français a été restauré à partir de la version lisible de `site-de-vente1`, puis les liens, le logo et l'affichage mobile ont été corrigés.

Le formulaire d'origine demandait un numéro de carte et préparait un envoi par courriel. Il a été entièrement retiré. La page contact ne collecte aucune information. Un bandeau permanent indique le statut de démonstration ; les liens de réseaux sociaux non configurés sont présentés sans renvoi externe.

Le HTML/CSS et les ressources visuelles d'origine sont conservés. Les corrections ont été réalisées avec assistance IA. Les images du projet initial n'ont pas de licences documentées dans le dépôt ; cette publication n'accorde aucun droit de réutilisation sur ces images.

## Vérification

```sh
python tests/check_site.py
```

Le contrôle valide le décodage UTF-8, les liens locaux avec leur casse exacte, les images, les ressources CSS, les ancres, et l'absence de formulaires et de liens `mailto:` dans les pages publiques.

Le workflow `.github/workflows/pages.yml` déploie les fichiers statiques de la branche `main` sur GitHub Pages. Aucun secret ni clé API n'est nécessaire.
