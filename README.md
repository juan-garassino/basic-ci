# basic-ci

A small repo that shows CI/CD with GitHub Actions.

- **CI**: on every push and pull request, GitHub installs Python, installs the packages and runs `make` (pylint, then pytest).
- **CD**: when a change lands on `main` and the tests pass, GitHub builds the Docker image and deploys the API to Google Cloud Run.

Both jobs are in `.github/workflows/python-ci.yml`.

## Run it on your machine

```bash
pip install -r requirements.txt
make                                  # pylint + pytest
uvicorn api.fast:app --reload         # the API on http://localhost:8000
```

## Turn on the deploy job

The deploy job is skipped until these three repository variables exist
(Settings > Secrets and variables > Actions > Variables):

| Variable | Example |
|---|---|
| `GCP_PROJECT` | `my-project` |
| `GCP_WIF_PROVIDER` | `projects/123456/locations/global/workloadIdentityPools/github/providers/github` |
| `GCP_SERVICE_ACCOUNT` | `deployer@my-project.iam.gserviceaccount.com` |

## See CD work

Change the greeting in `api/fast.py` on a branch, open a pull request, merge it.
Watch the Actions tab, then refresh the Cloud Run URL.
