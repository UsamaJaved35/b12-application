#!/usr/bin/env python3
"""
B12 Application Submission Script

This script submits a job application to B12 with proper HMAC-SHA256 signing.
"""

import argparse
import hashlib
import hmac
import json
import sys
from datetime import datetime, timezone

import requests


SIGNING_SECRET = "hello-there-from-b12"
SUBMISSION_URL = "https://b12.io/apply/submission"


def generate_timestamp():
    """Generate ISO 8601 timestamp in UTC."""
    return datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')


def create_payload(name, email, resume_link, repository_link, action_run_link, timestamp=None):
    """Create the application payload with all required fields."""
    if timestamp is None:
        timestamp = generate_timestamp()
    
    payload = {
        "timestamp": timestamp,
        "name": name,
        "email": email,
        "resume_link": resume_link,
        "repository_link": repository_link,
        "action_run_link": action_run_link
    }
    
    return payload


def canonicalize_json(payload):
    """
    Canonicalize JSON: UTF-8 encoded, sorted keys, compact separators.
    """
    return json.dumps(
        payload,
        ensure_ascii=False,
        sort_keys=True,
        separators=(',', ':')
    )


def generate_signature(payload_json, secret):
    """
    Generate HMAC-SHA256 signature for the payload.
    
    Args:
        payload_json: Canonicalized JSON string
        secret: Signing secret
    
    Returns:
        Signature in format "sha256={hex_digest}"
    """
    # Encode both the secret and payload as UTF-8
    secret_bytes = secret.encode('utf-8')
    payload_bytes = payload_json.encode('utf-8')
    
    # Generate HMAC-SHA256
    hmac_obj = hmac.new(secret_bytes, payload_bytes, hashlib.sha256)
    hex_digest = hmac_obj.hexdigest()
    
    return f"sha256={hex_digest}"


def submit_application(payload_json, signature):
    """
    Submit the application to B12.
    
    Args:
        payload_json: Canonicalized JSON payload
        signature: HMAC-SHA256 signature
    
    Returns:
        Response JSON containing success status and receipt
    """
    headers = {
        "Content-Type": "application/json",
        "X-Signature-256": signature
    }
    
    response = requests.post(
        SUBMISSION_URL,
        data=payload_json,
        headers=headers
    )
    
    # Raise an exception for bad status codes
    response.raise_for_status()
    
    return response.json()


def main():
    parser = argparse.ArgumentParser(
        description="Submit a job application to B12"
    )
    parser.add_argument("--name", required=True, help="Usama Javed")
    parser.add_argument("--email", required=True, help="devbyusama007@gmail.com")
    parser.add_argument("--resume-link", required=True, help="https://flowcv.com/resume/wsd9db4ij3")
    parser.add_argument("--repository-link", required=True, help="https://github.com/UsamaJaved35/b12-application")
    parser.add_argument("--action-run-link", required=True, help="Link to the CI/CD action run")
    parser.add_argument("--timestamp", help="ISO 8601 timestamp (defaults to current time)")
    
    args = parser.parse_args()
    
    # Create payload
    payload = create_payload(
        name=args.name,
        email=args.email,
        resume_link=args.resume_link,
        repository_link=args.repository_link,
        action_run_link=args.action_run_link,
        timestamp=args.timestamp
    )
    
    # Canonicalize JSON
    payload_json = canonicalize_json(payload)
    
    print("=" * 80)
    print("B12 APPLICATION SUBMISSION")
    print("=" * 80)
    print(f"\nCanonical Payload:\n{payload_json}\n")
    
    # Generate signature
    signature = generate_signature(payload_json, SIGNING_SECRET)
    print(f"Signature: {signature}\n")
    
    # Submit application
    print(f"Submitting to {SUBMISSION_URL}...")
    try:
        response = submit_application(payload_json, signature)
        
        print("\n" + "=" * 80)
        print("SUBMISSION SUCCESSFUL!")
        print("=" * 80)
        print(f"\nReceipt: {response.get('receipt', 'N/A')}")
        print(f"Success: {response.get('success', False)}\n")
        
        return 0
    except requests.exceptions.RequestException as e:
        print("\n" + "=" * 80)
        print("SUBMISSION FAILED!")
        print("=" * 80)
        print(f"\nError: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Status Code: {e.response.status_code}")
            print(f"Response: {e.response.text}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
