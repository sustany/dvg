# DVG · Intent and digital evidence

**How can a digital record show what someone actually meant to do?** DVG is a vocabulary project started in 2021. It connects everyday language about decisions to the records that software can preserve.

[Browse the original wiki](https://github.com/sustany/dvg/wiki) · [Read about agency](https://github.com/sustany/dvg/wiki/Agency) · [Work through an example](REVIEW-EXAMPLE.md)

## Does a saved draft authorize sending?

`python3 review/example.py`

The human decision applies only to version 2 for Office A. The program rejects version 3 and Office B.

[Reproduce the checks](review/RESULTS.md) · [GitHub runs](https://github.com/sustany/dvg/actions)

## One request, four different claims

Imagine a person asks an assistant to draft a letter.

| Claim | Evidence a reviewer could look for | What remains open |
| --- | --- | --- |
| The person intended to write | A request to prepare a draft | Did they want it sent? |
| The person approved a version | A decision tied to the text and recipient | Did the service act on it? |
| The service carried out the action | A record of the exact submission | Did it arrive? |
| The destination received it | An acknowledgment from the receiving system | Did anyone read it? |

## How this work fits together

The original project starts with language, then organizes concepts and their relationships so different software systems can use them consistently. A term such as “sent” needs a specific event behind it.

Later work on the [Open Legal Intake Protocol](https://olip.ai/governance/) applies a related question to sharing information with a lawyer. DVG remains an independent research project. Its examples describe possible evidence and make no claim about legal admissibility.

## Suggest a definition

Use the [review exercise](REVIEW-EXAMPLE.md). Give the term, a fictional example, a counterexample and the observation that would distinguish them. Keep personal and client information out of the discussion.
