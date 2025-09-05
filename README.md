
# Test Lab (Docker Compose)

**What this repo proves:** One-command spin-up of a test environment (API service + tests).

## Usage
```bash
make up        # build and start API + run tests
make test      # re-run tests only
make down      # stop & clean
```

CI workflow builds the compose stack and runs tests on every push.
