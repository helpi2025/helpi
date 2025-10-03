#!/usr/bin/env bash
set -e
API="https://api.helpi.it/api"
echo "[1/2] Test LEAD"
curl -sS -X POST "$API/lead/" -H "Content-Type: application/json" -d '{ 
  "name":"Test Lead",
  "email":"helpi.amministrazione@gmail.com",
  "phone":"+39 3899209806",
  "service_interest":"Forfettario",
  "source":"curl-test",
  "message":"Prova lead",
  "consent":true,
  "honeypot":""
}' | jq . || true

echo "[2/2] Test FEEDBACK"
curl -sS -X POST "$API/feedback/" -H "Content-Type: application/json" -d '{ 
  "name":"Test",
  "email":"helpi.amministrazione@gmail.com",
  "rating":5,
  "message":"Ottimo servizio",
  "consent":true,
  "honeypot":""
}' | jq . || true
