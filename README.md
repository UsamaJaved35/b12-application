# B12 Application Submission

This repository contains an automated system for submitting job applications to B12 using Python and GitHub Actions.

## Overview

The submission system includes:
- **Python script** (`submit_application.py`) that handles the application submission with proper HMAC-SHA256 signing
- **GitHub Actions workflow** (`.github/workflows/submit-application.yml`) that automates the submission process

## How It Works

The script:
1. Generates an ISO 8601 timestamp
2. Creates a JSON payload with your application details
3. Canonicalizes the JSON (UTF-8 encoded, alphabetically sorted keys, compact separators)
4. Computes an HMAC-SHA256 signature using the signing secret
5. POSTs to `https://b12.io/apply/submission` with the `X-Signature-256` header
6. Prints the submission receipt

## Usage

### Option 1: Run via GitHub Actions (Recommended)

1. **Navigate to Actions tab** in your GitHub repository
2. **Select "Submit B12 Application"** workflow
3. **Click "Run workflow"**
4. **Fill in the required information:**
   - Your full name
   - Your email address
   - Link to your resume (PDF, HTML, or LinkedIn profile)
5. **Click "Run workflow"** to start
6. **View the workflow run** to see the submission receipt in the logs

The workflow will automatically use:
- **Repository link**: Your GitHub repository URL
- **Action run link**: The specific workflow run URL

### Option 2: Run Locally

You can also run the script locally for testing:

```bash
# Install dependencies
pip install requests

# Run the script
python submit_application.py \
  --name "Your Name" \
  --email "you@example.com" \
  --resume-link "https://your-resume-link.com" \
  --repository-link "https://github.com/yourusername/yourrepo" \
  --action-run-link "https://github.com/yourusername/yourrepo/actions/runs/12345"
```

## Finding Your Submission Receipt

After the workflow completes:

1. Go to the **Actions** tab in your repository
2. Click on the completed workflow run
3. Click on the **"submit"** job
4. Expand the **"Submit application"** step
5. Look for the output containing:
   ```
   SUBMISSION SUCCESSFUL!
   Receipt: your-submission-receipt
   ```
6. Copy the receipt value

## Technical Details

### Signature Generation

The script uses HMAC-SHA256 to sign the request:
- **Secret**: `hello-there-from-b12`
- **Algorithm**: HMAC-SHA256
- **Header format**: `X-Signature-256: sha256={hex_digest}`

### JSON Canonicalization

The payload is canonicalized to ensure consistent signing:
- UTF-8 encoding
- Alphabetically sorted keys
- Compact separators (no extra whitespace)

Example canonical payload:
```json
{"action_run_link":"https://github.com/user/repo/actions/runs/123","email":"you@example.com","name":"Your Name","repository_link":"https://github.com/user/repo","resume_link":"https://resume.com","timestamp":"2026-01-20T10:04:37.000Z"}
```

## Requirements

- Python 3.7+
- `requests` library

## Files

- `submit_application.py` - Main submission script
- `.github/workflows/submit-application.yml` - GitHub Actions workflow
- `README.md` - This file

## Troubleshooting

### Workflow fails with "Invalid signature"
- Ensure the JSON is properly canonicalized
- Verify the signing secret is correct
- Check that the timestamp is in ISO 8601 format

### Workflow fails with "Missing required field"
- Verify all inputs are provided when triggering the workflow
- Check that the environment variables are properly set

## License

This project is provided as-is for B12 application submission.
