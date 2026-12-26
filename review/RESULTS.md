# Does a saved draft authorize sending?

**Local review · December 26, 2026** · [Source before this change](https://github.com/sustany/dvg/tree/8a9a9a9f22ac0b4d07614654edb2ca53a4d9ec05)

The attribution example passed. The tracked-file checks rejected the synthetic credential marker.

## Run it yourself

From a clean Git checkout use Python 3.12. The short example needs no account or installation of packages.

```sh
python3 review/example.py
python3 review/check.py
```

The human decision applies only to version 2 for Office A. The program rejects version 3 and Office B.

A [vocabulary exercise](../REVIEW-EXAMPLE.md) models who acted, what they approved and which record it concerned. It cannot establish the legal effect of an actual record.

## What the checks cover

[The checker](check.py) inspects tracked text for selected credential markers, checks the required review files and tests three synthetic rejection cases.  These checks cannot rule out every security issue. Package results apply only to the dependency lists audited on the review date.

The [workflow](../.github/workflows/evidence.yml) includes checking the tracked text and running the example. This repository has no application build in this check. Look up the exact revision in [GitHub Actions](https://github.com/sustany/dvg/actions) to distinguish a hosted result from this local review.
