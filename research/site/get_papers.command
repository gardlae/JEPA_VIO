#!/bin/bash
# Downloads the paper PDFs listed in papers/papers.tsv into papers/. Skips files you already have.
# Mac: double-click (if macOS blocks it, right-click > Open). Linux: bash get_papers.command
cd "$(dirname "$0")/papers" || exit 1
ok=0; fail=0
while IFS=$'\t' read -r id url; do
  [ -z "$id" ] && continue
  if [ -s "$id.pdf" ] && head -c 5 "$id.pdf" | grep -q '%PDF'; then continue; fi
  echo "Downloading $id"
  if curl -sSL --fail -A "Mozilla/5.0" --max-time 120 -o "$id.pdf.part" "$url" && head -c 5 "$id.pdf.part" | grep -q '%PDF'; then
    mv "$id.pdf.part" "$id.pdf"; ok=$((ok+1))
  else
    rm -f "$id.pdf.part"; echo "  could not get $id ($url)"; fail=$((fail+1))
  fi
  sleep 2
done < papers.tsv
echo; echo "Done: $ok downloaded, $fail failed. PDFs are in $(pwd)"
read -r -p "Press Return to close."
