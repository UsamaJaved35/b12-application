#!/usr/bin/env python3
"""Test script to verify HMAC-SHA256 signature generation."""

import hashlib
import hmac
import json

# Example payload from the requirements
payload = {
    "timestamp": "2026-01-06T16:59:37.571Z",
    "name": "Your name",
    "email": "you@example.com",
    "resume_link": "https://pdf-or-html-or-linkedin.example.com",
    "repository_link": "https://link-to-github-or-other-forge.example.com/your/repository",
    "action_run_link": "https://link-to-github-or-another-forge.example.com/your/repository/actions/runs/run_id"
}

# Canonicalize JSON
canonical_json = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

print("Canonical JSON:")
print(canonical_json)
print()

# Expected canonical form
expected_canonical = '{"action_run_link":"https://link-to-github-or-another-forge.example.com/your/repository/actions/runs/run_id","email":"you@example.com","name":"Your name","repository_link":"https://link-to-github-or-other-forge.example.com/your/repository","resume_link":"https://pdf-or-html-or-linkedin.example.com","timestamp":"2026-01-06T16:59:37.571Z"}'

print("Expected canonical JSON:")
print(expected_canonical)
print()

print(f"Canonical JSON matches expected: {canonical_json == expected_canonical}")
print()

# Generate HMAC-SHA256 signature
secret = "hello-there-from-b12"
secret_bytes = secret.encode('utf-8')
payload_bytes = canonical_json.encode('utf-8')

hmac_obj = hmac.new(secret_bytes, payload_bytes, hashlib.sha256)
hex_digest = hmac_obj.hexdigest()

print(f"Generated hex digest: {hex_digest}")
print(f"Expected hex digest:  c5db257a56e3c258ec1162459c9a295280871269f4cf70146d2c9f1b52671d45")
print(f"Signature matches expected: {hex_digest == 'c5db257a56e3c258ec1162459c9a295280871269f4cf70146d2c9f1b52671d45'}")
