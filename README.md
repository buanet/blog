# blog.buanet.de

Der Blog verwendet Hugo Extended 0.174.0 und LoveIt 0.4.5 als Git-Submodul.
Für das eigene Farbschema in `assets/css/_custom.scss` muss Dart Sass
(bei GitHub Pages Version 2.3.0) als `sass` im PATH verfügbar sein.

## Lokale Vorschau

```sh
git submodule update --init --recursive
hugo server
```

Mit `hugo server -D` erscheinen auch Entwürfe.

## Neuer Beitrag

`hugo new content posts/mein-beitrag.md` erstellt aus `archetypes/posts.md`
einen Entwurf mit aktuellem Datum.

## Veröffentlichung

`hugo --minify --panicOnWarning` führt den Produktionsbuild aus.
GitHub Actions prüft Pull Requests und veröffentlicht den Stand von
`main` auf GitHub Pages. Die Basis-URL steht in `hugo.yml`.
Für einen frischen Build ein leeres Zielverzeichnis mit `--destination` angeben.

Bei einem Theme-Update die Datei `layouts/posts/single.html` mit der
Theme-Vorlage vergleichen. Sie bindet zusätzlich die Autorenbox ein.

## Links prüfen

Für die lokale Prüfung mit Python 3.9 oder neuer und curl:

```sh
ziel=$(mktemp -d)
hugo --minify --panicOnWarning --destination "$ziel" &&
  python3 scripts/check_links.py "$ziel" --external
```

Ohne `--external` prüft das Skript nur lokale Ziele und Sprungmarken im
erzeugten HTML. Fehlende Ziele stoppen den Build vor der Veröffentlichung.

Dienstags um 05:23 UTC prüft GitHub Actions zusätzlich externe HTTP-Links.
Der Lauf lässt sich unter „Hugo auf GitHub Pages“ mit der Option
„Externe Links prüfen, ohne zu veröffentlichen“ manuell starten.
HTTP 404 und 410 lassen die Prüfung fehlschlagen. Andere Fehler wie
Zeitüberschreitungen oder Zugriffssperren erscheinen zur manuellen Prüfung
im Protokoll. Externe Sprungmarken werden nicht geprüft.

## Lizenzen

- Eigener Quellcode, Skripte und Codebeispiele stehen unter [MIT](LICENSE).
- Eigene Beiträge und Abbildungen stehen grundsätzlich unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de).
- Profilbild, Logos und fremde Inhalte sind von dieser Freigabe ausgenommen.
  Bereits erteilte MIT-Nutzungsrechte bleiben bestehen.

Die [Lizenzseite](content/license.md) enthält den genauen Umfang und die
Drittanbieterhinweise. Bei Theme-Updates die ausgelieferten Bibliotheken mit
`themes/LoveIt/assets/lib/VERSION.md` abgleichen und die Hinweise aktualisieren.
