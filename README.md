# blog.buanet.de

Der Blog verwendet Hugo Extended 0.174.0 und LoveIt 0.4.5 als Git-Submodul.
Für das eigene Farbschema in `assets/css/_custom.scss` muss Dart Sass
(bei GitHub Pages Version 1.97.3) als `sass` im PATH verfügbar sein.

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
