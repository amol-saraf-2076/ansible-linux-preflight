# Linux maintenance preflight

Hold maintenance when the root filesystem has little free space or evidence is missing.

## Run locally

Use Python 3.11 or newer with the standard library. The sample uses synthetic data.

    python check.py < facts.json
    python -m unittest -v

## Sample output

```text
{"review": []}
```

## Exercise

Set size_available to 1000. The process exits 1 at the 10% boundary. Check large logs and verify the mount before approving work.

## Operational notes

On a Linux lab machine with ansible-core installed, run `ansible-playbook -i inventory.ini preflight.yml`. This inventory targets localhost. The play gathers facts serially, then delegates evaluation to the controller. Free memory below 5% prompts a cache review. It does not establish memory pressure by itself.
