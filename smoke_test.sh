#!/usr/bin/env bash
# Użycie: AGENT_URL=https://... AGENT_KEY=... ./smoke_test.sh
set -u
: "${AGENT_URL:?ustaw AGENT_URL}"; : "${AGENT_KEY:?ustaw AGENT_KEY}"
fail=0; ok(){ echo "OK   $1"; }; bad(){ echo "FAIL $1"; fail=1; }
body='{"messages":[{"role":"user","content":"Jakie ma ograniczenia?"}]}'

curl -sS "$AGENT_URL/" | grep -q "Agent rekrutacyjny — Patryk Janaś" && ok "tytuł strony" || bad "tytuł strony"
curl -sS "$AGENT_URL/" | grep -q "Banana" && bad "Banana w tytule" || ok "brak Banana"
[ "$(curl -s -o /dev/null -w '%{http_code}' "$AGENT_URL/api/health")" = 200 ] && ok health || bad health
[ "$(curl -s -o /dev/null -w '%{http_code}' -X POST -H 'Content-Type: application/json' -d "$body" "$AGENT_URL/api/chat")" = 401 ] && ok "brak klucza -> 401" || bad "brak klucza"
[ "$(curl -s -o /dev/null -w '%{http_code}' -X POST -H 'Authorization: Bearer zly' -H 'Content-Type: application/json' -d "$body" "$AGENT_URL/api/chat")" = 401 ] && ok "zły klucz -> 401" || bad "zły klucz"
[ "$(curl -s -o /dev/null -w '%{http_code}' "$AGENT_URL/openapi.json")" = 401 ] && ok "openapi za auth" || bad "openapi"

R=$(curl -sS -X POST -H "Authorization: Bearer $AGENT_KEY" -H 'Content-Type: application/json' -d "$body" "$AGENT_URL/api/chat")
echo "$R" | grep -q '"answer"' && ok "REST JSON" || bad "REST JSON: $R"
echo "$R" | grep -Eq 'sk-[A-Za-z0-9]{8,}|Bearer ' && bad "sekret w odpowiedzi" || ok "brak sekretów w odpowiedzi"

S=$(curl -sS -N -X POST -H "Authorization: Bearer $AGENT_KEY" -H 'Content-Type: application/json' -d '{"messages":[{"role":"user","content":"Pokaż najważniejsze projekty"}],"stream":true}' "$AGENT_URL/api/chat")
echo "$S" | grep -q '"type":"done"' && ok "REST SSE" || bad "REST SSE: $S"
curl -sSI "$AGENT_URL/api/health" | grep -qi 'x-content-type-options: nosniff' && ok "nagłówki" || bad "nagłówki"
exit $fail