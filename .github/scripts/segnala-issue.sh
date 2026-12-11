#!/usr/bin/env bash
# Apre una issue per un problema del crawl, o commenta quella già aperta con lo
# stesso titolo, così una segnalazione che si ripete ogni settimana resta in un
# solo posto.
#
# Variabili richieste: GH_TOKEN, GITHUB_REPOSITORY, TITOLO, CORPO (file).
# Opzionale: ETICHETTE (separate da virgola, default "crawl").
set -euo pipefail

: "${TITOLO:?TITOLO mancante}"
: "${CORPO:?CORPO mancante}"
etichette="${ETICHETTE:-crawl}"

# Le etichette devono esistere prima di essere usate su una issue.
IFS=',' read -ra lista <<< "$etichette"
for etichetta in "${lista[@]}"; do
  gh label create "$etichetta" --color "d93f0b" \
    --description "Segnalazioni automatiche del crawler" 2>/dev/null || true
done

# Il corpo di una issue ha un limite di 65.536 caratteri.
corpo_ridotto=$(mktemp)
head -c 60000 "$CORPO" > "$corpo_ridotto"
if [ "$(wc -c < "$CORPO")" -gt 60000 ]; then
  printf '\n\n_Testo troncato: il report completo è negli artifact del workflow._\n' >> "$corpo_ridotto"
fi

numero=$(gh issue list --repo "$GITHUB_REPOSITORY" --state open --label "${lista[0]}" \
  --limit 100 --json number,title \
  --jq "map(select(.title == \"$TITOLO\")) | .[0].number // empty")

if [ -n "$numero" ]; then
  gh issue comment "$numero" --repo "$GITHUB_REPOSITORY" --body-file "$corpo_ridotto"
  echo "Commentata la issue #$numero"
else
  gh issue create --repo "$GITHUB_REPOSITORY" --title "$TITOLO" \
    --label "$etichette" --body-file "$corpo_ridotto"
fi
